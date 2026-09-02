import cv2
import os
import sys
from pathlib import Path

# Automatyczne dodanie folderu 'src' do ścieżki, żeby test widział Twoje moduły
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, os.path.join(BASE_DIR, "src"))

# Importujemy instancję naszej nowej klasy wizyjnej
from rubiks_backend.core.vision import vision_processor

def testuj_krok_po_kroku(sciezka_do_zdjecia):
    print(f"\n{'-'*50}\nOtwieram plik: {sciezka_do_zdjecia}")
    obraz = cv2.imread(sciezka_do_zdjecia)

    if obraz is None:
        print(f"Błąd: Nie udało się wczytać zdjęcia. Sprawdź ścieżkę: {sciezka_do_zdjecia}")
        return
        
    nazwa_bazowa = Path(sciezka_do_zdjecia).stem
    
    # Tworzymy foldery docelowe bezpośrednio w folderze tests/
    # folder_etapy = os.path.join(os.path.dirname(__file__), "etapy_wizji")
    folder_kwadraty = os.path.join(os.path.dirname(__file__), "wyciete_kwadraty")
    os.makedirs(folder_etapy, exist_ok=True)
    os.makedirs(folder_kwadraty, exist_ok=True)

    try:
        # Używamy metody z naszej nowej klasy z włączoną flagą debug=True!
        (
            (x, y, w, h),
            krawedzie,
            zamkniete_krawedzie,
            maska,
            czysta_maska,
            obraz_z_konturem,
            obraz_koncowy,
            kontur
        ) = vision_processor.znajdz_glowna_sciane(obraz, debug=True)

    except Exception as e:
        print(f"Algorytm przerwał działanie: {e}")
        return

    # --- WIZUALIZACJA I ZAPIS ETAPÓW ---
    # print(f"Zapisuję etapy do folderu 'tests/etapy_wizji/'.")
    print("Naciśnij dowolny klawisz w okienku, aby przejść do następnego kroku (lub 'q' aby wyjść).")

    okna = [
        ("1. Oryginal", "1_oryginal", obraz),
        ("2. Krawedzie Canny", "2_krawedzie", krawedzie),
        ("3. Wybrany kontur", "3_wybrany_kontur", obraz_z_konturem),
        ("4. Wypelniona maska", "4_wypelniona_maska", maska),
        ("5. Po MORPH_OPEN", "5_po_morph_open", czysta_maska),
        ("6. Kontur koncowy", "6_kontur_koncowy", obraz_koncowy)
    ]

    for nazwa_okna, fragment_nazwy_pliku, img in okna:
        # sciezka_zapisu = os.path.join(folder_etapy, f"{nazwa_bazowa}_{fragment_nazwy_pliku}.jpg")
        # cv2.imwrite(sciezka_zapisu, img)

        cv2.namedWindow(nazwa_okna, cv2.WINDOW_NORMAL)
        cv2.resizeWindow(nazwa_okna, 800, 600)
        cv2.imshow(nazwa_okna, img)

        klawisz = cv2.waitKey(0) & 0xFF
        if klawisz == ord('q'):
            cv2.destroyAllWindows()
            return

        cv2.destroyWindow(nazwa_okna)

    # --- WYCIĘCIE I ZAPIS 9 ŚRODKÓW ---
    # Używamy metody z klasy, przekazując znalezione współrzędne
    probki = vision_processor.wytnij_9_srodkow(obraz, x, y, w, h)
    
    print(f"Zapisuję 9 próbek do folderu 'tests/wyciete_kwadraty/'.")

    for i, probka in enumerate(probki):
        sciezka_probki = os.path.join(folder_kwadraty, f"{nazwa_bazowa}_sektorekczekrtyreghijklmn_{i+1}.jpg")
        cv2.imwrite(sciezka_probki, probka)

        nazwa = f"Probka {i + 1}"
        cv2.namedWindow(nazwa, cv2.WINDOW_NORMAL)
        cv2.resizeWindow(nazwa, 150, 150)
        cv2.imshow(nazwa, probka)

    print(f"Wycięto i zapisano 9 próbek z {nazwa_bazowa}. Naciśnij klawisz, by zamknąć okna.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    # Szukamy zdjęć w katalogu test_data
    katalog_testowy = os.path.join(os.path.dirname(__file__), "test_data")
    sciany = ["face_B", "face_D", "face_F", "face_L", "face_R", "face_U"]
    
    for sciana in sciany:
        sciezka = os.path.join(katalog_testowy, f"{sciana}.jpg")
        if os.path.exists(sciezka):
            testuj_krok_po_kroku(sciezka)
        else:
            print(f"\nPominięto: brak pliku {sciezka}")