import cv2
import numpy as np

##########################################################################################################################
# Stałe parametry do przetwarzania obrazu
###########################################################################################################################


pierwszy_prog_krawedzi = 50  # Pierwszy próg dla detekcji krawędzi Canny
drugi_prog_krawedzi = 100  # Drugi próg dla detekcji krawędzi Canny
rozmycie_ksztaltu = (9, 9)  # Rozmycie Gaussa dla wygładzenia obrazu przed detekcją krawędzi
rozmiar_elementu_strukturalnego_otwarcia = (41, 41)  # Rozmiar kernela dla operacji morfologicznego otwarcia (usuwanie gałęzi)
procent_marginesu = 0.25  # Margines obcinający ramki w każdym sektorze (25% szerokości i wysokości sektora)



class ZleZdjecieError(Exception):
    pass

def znajdz_glowna_sciane_debug(obraz):

    # 1. Rozmycie obrazu
    rozmyty = cv2.GaussianBlur(obraz, rozmycie_ksztaltu, 0)

    # 2. Rozdzielenie kanałów
    b, g, r = cv2.split(rozmyty)

    hsv = cv2.cvtColor(rozmyty, cv2.COLOR_BGR2HSV)
    _, s, _ = cv2.split(hsv)

    # 3. Detekcja krawędzi Canny
    kraw_b = cv2.Canny(b, pierwszy_prog_krawedzi, drugi_prog_krawedzi)
    kraw_g = cv2.Canny(g, pierwszy_prog_krawedzi, drugi_prog_krawedzi)
    kraw_r = cv2.Canny(r, pierwszy_prog_krawedzi, drugi_prog_krawedzi)
    kraw_s = cv2.Canny(s, pierwszy_prog_krawedzi, drugi_prog_krawedzi)      

    krawedzie = kraw_b | kraw_g | kraw_r | kraw_s

    # 4. Zamknięcie krawędzi (opcjonalne, ale może pomóc w zamknięciu konturów)
    kernel = np.ones((5, 5), np.uint8)
    zamkniete_krawedzie = cv2.morphologyEx(krawedzie, cv2.MORPH_CLOSE, kernel)


    # 4. Znalezienie konturów
    kontury, _ = cv2.findContours(zamkniete_krawedzie, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    kontury = sorted(kontury, key=cv2.contourArea, reverse=True)

    if not kontury:
        raise ZleZdjecieError("Nie znaleziono żadnych obiektów.")

    brudny_kontur = kontury[0]


    # --------------------------------------------------
    # DEBUG: obraz z wybranym konturem
    # --------------------------------------------------

    obraz_z_konturem = obraz.copy()
    cv2.drawContours(obraz_z_konturem, [brudny_kontur], -1, (0, 255, 0), 3)


    # 5. Odcinanie odgałęzień
    # Tworzymy maskę
    maska = np.zeros(obraz.shape[:2], dtype=np.uint8)
    cv2.drawContours(maska, [brudny_kontur], -1, 255, -1)

    # 6. Morfologiczne otwarcie
    gruby_kernel = np.ones(rozmiar_elementu_strukturalnego_otwarcia, np.uint8)
    czysta_maska = cv2.morphologyEx(maska, cv2.MORPH_OPEN, gruby_kernel)

    # 7. Szukanie konturu na nowej masce
    czyste_kontury, _ = cv2.findContours(czysta_maska, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if not czyste_kontury:
        raise ZleZdjecieError("Po usunięciu szumów obiekt zniknął.")

    najwiekszy_kontur = max(czyste_kontury, key=cv2.contourArea)

    # 8. Prostokąt obejmujący kontur
    x, y, w, h = cv2.boundingRect(najwiekszy_kontur)


    # --------------------------------------------------
    # DEBUG: końcowy kontur + prostokąt
    # --------------------------------------------------

    obraz_koncowy = obraz.copy()

    cv2.drawContours(
        obraz_koncowy,
        [najwiekszy_kontur],
        -1,
        (0, 255, 0),
        3
    )

    cv2.rectangle(
        obraz_koncowy,
        (x, y),
        (x + w, y + h),
        (0, 0, 255),
        3
    )

    # 9. Walidacje wielkości i Aspect Ratio

    pole = w * h

    if pole < (obraz.shape[0] * obraz.shape[1] * 0.05): # Jeśli obiekt zajmuje mniej niż 5% obrazu
        raise ZleZdjecieError("Obiekt za mały.")

    proporcja = w / float(h)

    if proporcja < 0.8 or proporcja > 1.2:
        raise ZleZdjecieError(
            f"Wykryto prostokąt "
            f"(proporcja {proporcja:.2f}), "
            f"nie kwadrat.")

    # ZWRACAMY DANE + OBRAZY DEBUGOWE
    return (
        (x, y, w, h),
        krawedzie,
        zamkniete_krawedzie if 'zamkniete_krawedzie' in locals() else krawedzie,
        maska,
        czysta_maska,
        obraz_z_konturem,
        obraz_koncowy,
        najwiekszy_kontur
    )

#########################################################################################################################
# FUNKCJA WYCIĘCIA 9 ŚRODKÓW Z KAŻDEGO SEKTORA
# Input: obraz, x - współrzędna x górnego lewego rogu, y - współrzędna y górnego lewego rogu, w - szerokość, h - wysokość
# Output: lista 9 wyciętych środków
##########################################################################################################################
def wytnij_9_srodkow(obraz, x, y, w, h):
   
    szerokosc_sektora = w // 3
    wysokosc_sektora = h // 3
    
    margines_x = int(szerokosc_sektora * 0.25)
    margines_y = int(wysokosc_sektora * 0.25)
    
    wyciete_srodki = []
    
    for wiersz in range(3):
        for kolumna in range(3):
            # Obliczamy współrzędne początkowe danego sektora
            start_x = x + (kolumna * szerokosc_sektora)
            start_y = y + (wiersz * wysokosc_sektora)
            
            # Wycinek obrazu z uwzględnieniem marginesu obcinającego ramki!
            srodek = obraz[
                start_y + margines_y : start_y + wysokosc_sektora - margines_y,
                start_x + margines_x : start_x + szerokosc_sektora - margines_x
            ]
            wyciete_srodki.append(srodek)
            
    return wyciete_srodki


###########################################################################################################################
# GŁÓWNY PUNKT WEJŚCIA WYWOŁYWANY PRZEZ ENDPOINT W ROUTES.PY
# Input: plik_zdjecia - plik obrazu w formacie bytes
# Output: lista 9 wyciętych środków
###########################################################################################################################
def analizuj_zdjecie(plik_zdjecia):
    """Główny punkt wejścia wywoływany przez endpoint w routes.py"""
    # 1. Dekodowanie pliku (pominięte dla zwięzłości, analogiczne jak wcześniej)
    obraz = wczytaj_obraz_z_pamieci(plik_zdjecia) 
    
    # 2. Znalezienie głównej ściany
    x, y, w, h = znajdz_glowna_sciane(obraz)
    
    # 3. Wycięcie 9 idealnych "próbek" kolorów
    probki_kolorow = wytnij_9_srodkow(obraz, x, y, w, h)
    
    # Próbki są teraz gotowe, aby wpaść prosto do modelu AI!
    return probki_kolorow