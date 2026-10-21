import cv2
import numpy as np

class ZleZdjecieError(Exception):
    pass

class VisionProcessor:
    def __init__(self, 
                 pierwszy_prog_krawedzi=50, 
                 drugi_prog_krawedzi=100, 
                 rozmycie_ksztaltu=(9, 9), 
                 rozmiar_elementu_strukturalnego_otwarcia=(51, 51), 
                 procent_marginesu=0.25):

        self.pierwszy_prog = pierwszy_prog_krawedzi
        self.drugi_prog = drugi_prog_krawedzi
        self.rozmycie = rozmycie_ksztaltu
        self.kernel_otwarcia = rozmiar_elementu_strukturalnego_otwarcia
        self.margines = procent_marginesu

    def znajdz_glowna_sciane(self, obraz, debug=False):

        # 1. Rozmycie obrazu
        rozmyty = cv2.GaussianBlur(obraz, self.rozmycie, 0)

        # 2. Rozdzielenie kanałów (BGR i S z HSV)
        b, g, r = cv2.split(rozmyty)
        hsv = cv2.cvtColor(rozmyty, cv2.COLOR_BGR2HSV)
        _, s, _ = cv2.split(hsv)

        # 3. Detekcja krawędzi Canny na 4 kanałach
        kraw_b = cv2.Canny(b, self.pierwszy_prog, self.drugi_prog)
        kraw_g = cv2.Canny(g, self.pierwszy_prog, self.drugi_prog)
        kraw_r = cv2.Canny(r, self.pierwszy_prog, self.drugi_prog)
        kraw_s = cv2.Canny(s, self.pierwszy_prog, self.drugi_prog)      

        krawedzie = kraw_b | kraw_g | kraw_r | kraw_s

        # 4. Zamknięcie krawędzi
        kernel = np.ones((5, 5), np.uint8)
        zamkniete_krawedzie = cv2.morphologyEx(krawedzie, cv2.MORPH_CLOSE, kernel)

        # 5. Znalezienie konturów
        kontury, _ = cv2.findContours(zamkniete_krawedzie, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        kontury = sorted(kontury, key=cv2.contourArea, reverse=True)

        if not kontury:
            raise ZleZdjecieError("Nie znaleziono żadnych obiektów (brak krawędzi).")

        brudny_kontur = kontury[0]

        # 6. Odcinanie odgałęzień
        maska = np.zeros(obraz.shape[:2], dtype=np.uint8)
        cv2.drawContours(maska, [brudny_kontur], -1, 255, -1)

        gruby_kernel = np.ones(self.kernel_otwarcia, np.uint8)
        czysta_maska = cv2.morphologyEx(maska, cv2.MORPH_OPEN, gruby_kernel)

        # 7. Szukanie czystego konturu
        czyste_kontury, _ = cv2.findContours(czysta_maska, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        if not czyste_kontury:
            raise ZleZdjecieError("Po usunięciu szumów obiekt zniknął (zbyt mocne rozmycie).")

        najwiekszy_kontur = max(czyste_kontury, key=cv2.contourArea)
        x, y, w, h = cv2.boundingRect(najwiekszy_kontur)

        # 8. Walidacja wielkości i proporcji
        pole = w * h
        if pole < (obraz.shape[0] * obraz.shape[1] * 0.05):
            raise ZleZdjecieError("Wykryty obiekt jest za mały (zajmuje <5% zdjęcia).")

        proporcja = w / float(h)
        if proporcja < 0.8 or proporcja > 1.2:
            raise ZleZdjecieError(f"Wykryto prostokąt (proporcja {proporcja:.2f}), a nie kwadrat.")

        # Zwracanie wyników z włączonym trybem deweloperskim
        if debug:
            obraz_z_konturem = np.zeros_like(obraz)
            cv2.drawContours(obraz_z_konturem, [brudny_kontur], -1, (0, 255, 0), 3)
            
            obraz_koncowy = obraz.copy()
            cv2.drawContours(obraz_koncowy, [najwiekszy_kontur], -1, (0, 255, 0), 3)
            cv2.rectangle(obraz_koncowy, (x, y), (x + w, y + h), (0, 0, 255), 3)
            
            return (x, y, w, h), krawedzie, zamkniete_krawedzie, maska, czysta_maska, obraz_z_konturem, obraz_koncowy, najwiekszy_kontur

        # Standardowy tryb produkcyjny
        return x, y, w, h

    def wytnij_9_srodkow(self, obraz, x, y, w, h):
        """Dzieli obszar kostki na 9 sektorów i zwraca ich wycinki po uwzględnieniu marginesów."""
        szerokosc_sektora = w // 3
        wysokosc_sektora = h // 3
        
        margines_x = int(szerokosc_sektora * self.margines)
        margines_y = int(wysokosc_sektora * self.margines)
        
        wyciete_srodki = []
        
        for wiersz in range(3):
            for kolumna in range(3):
                start_x = x + (kolumna * szerokosc_sektora)
                start_y = y + (wiersz * wysokosc_sektora)
                
                srodek = obraz[
                    start_y + margines_y : start_y + wysokosc_sektora - margines_y,
                    start_x + margines_x : start_x + szerokosc_sektora - margines_x
                ]
                wyciete_srodki.append(srodek)
                
        return wyciete_srodki

    def wczytaj_z_pamieci(self, plik_zdjecia):
        """Dekoduje ciąg bajtów do macierzy BGR OpenCV."""
        nparr = np.frombuffer(plik_zdjecia, np.uint8)
        obraz = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        if obraz is None:
            raise ZleZdjecieError("Nie udało się zdekodować przesyłanego pliku.")
        return obraz

    def analizuj_zdjecie(self, plik_zdjecia):
        """
        Główny punkt wejścia. Wczytuje zdjęcie, znajduje kostkę i zwraca listę 9 wycinków (obrazków).
        """
        obraz = self.wczytaj_z_pamieci(plik_zdjecia)
        x, y, w, h = self.znajdz_glowna_sciane(obraz, debug=False)
        probki_kolorow = self.wytnij_9_srodkow(obraz, x, y, w, h)
        
        return probki_kolorow

# Globalna instancja procesora
vision_processor = VisionProcessor()