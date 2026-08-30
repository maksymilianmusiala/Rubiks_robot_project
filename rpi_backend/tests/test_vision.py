import cv2
import os
from pathlib import Path
from rubiks_backend.core.vision import znajdz_glowna_sciane_debug, wytnij_9_srodkow

def testuj_krok_po_kroku(sciezka_do_zdjecia):

    print(f"\nOtwieram plik: {sciezka_do_zdjecia}")

    obraz = cv2.imread(sciezka_do_zdjecia)

    if obraz is None:
        print(
            "Błąd: Nie udało się wczytać zdjęcia. "
            "Sprawdź ścieżkę!"
        )
        return
        
    # Wyciągamy samą nazwę pliku bez rozszerzenia (np. "face_B") 
    # żeby zdjęcia nie nadpisywały się nawzajem!
    nazwa_bazowa = Path(sciezka_do_zdjecia).stem
    
    # Tworzymy foldery docelowe (jeśli nie istnieją)
    os.makedirs("etapy_wizji", exist_ok=True)
    os.makedirs("wyciete_kwadraty", exist_ok=True)

    # Uruchamiamy nasz algorytm
    try:

        (
            (x, y, w, h),
            krawedzie,
            zamkniete_krawedzie,
            maska,
            czysta_maska,
            obraz_z_konturem,
            obraz_koncowy,
            kontur
        ) = znajdz_glowna_sciane_debug(obraz)

    except Exception as e:

        print(
            f"Algorytm przerwał działanie: {e}"
        )
        return

    # --- WIZUALIZACJA I ZAPIS ETAPÓW ---
    
    print("Zapisuję etapy do folderu 'etapy_wizji/'.")
    print(
        "Naciśnij dowolny klawisz w okienku, "
        "aby przejść do następnego kroku "
        "(lub 'q' aby wyjść z całego programu)."
    )

    # Dodałem do krotki 3 argument - nazwę pliku do zapisu
    okna = [
        ("1. Oryginal", "1_oryginal", obraz),
        ("2. Krawedzie Canny", "2_krawedzie", krawedzie),
        ("3. Wybrany kontur", "3_wybrany_kontur", obraz_z_konturem),
        ("4. Wypelniona maska", "4_wypelniona_maska", maska),
        ("5. Po MORPH_OPEN", "5_po_morph_open", czysta_maska),
        ("6. Kontur koncowy", "6_kontur_koncowy", obraz_koncowy)
    ]

    for nazwa_okna, fragment_nazwy_pliku, img in okna:
        
        # 1. Zapis pliku na dysk
        sciezka_zapisu = os.path.join("etapy_wizji", f"{nazwa_bazowa}_{fragment_nazwy_pliku}.jpg")
        cv2.imwrite(sciezka_zapisu, img)

        # 2. Wyświetlanie w okienku
        cv2.namedWindow(
            nazwa_okna,
            cv2.WINDOW_NORMAL
        )

        cv2.resizeWindow(
            nazwa_okna,
            800,
            600
        )

        cv2.imshow(
            nazwa_okna,
            img
        )

        klawisz = cv2.waitKey(0) & 0xFF

        if klawisz == ord('q'):
            cv2.destroyAllWindows()
            return

        cv2.destroyWindow(nazwa_okna)

    # --- WYCIĘCIE I ZAPIS 9 ŚRODKÓW ---

    probki = wytnij_9_srodkow(
        obraz,
        x,
        y,
        w,
        h
    )
    
    print("Zapisuję 9 próbek do folderu 'wyciete_kwadraty/'.")

    for i, probka in enumerate(probki):
        
        # 1. Zapis wyciętego kwadratu
        sciezka_probki = os.path.join("wyciete_kwadraty", f"{nazwa_bazowa}_sektorunioczeku_{i+1}.jpg")
        cv2.imwrite(sciezka_probki, probka)

        # 2. Wyświetlanie
        nazwa = f"Probka {i + 1}"

        cv2.namedWindow(
            nazwa,
            cv2.WINDOW_NORMAL
        )

        cv2.resizeWindow(
            nazwa,
            150,
            150
        )

        cv2.imshow(
            nazwa,
            probka
        )

    print(
        f"Wycięto i zapisano 9 próbek z {nazwa_bazowa}. "
        "Naciśnij klawisz, by przejść do kolejnego zdjęcia (lub zamknąć)."
    )

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":

    testuj_krok_po_kroku(
        "tests/test_data/face_B.jpg"
    )

    testuj_krok_po_kroku(
        "tests/test_data/face_D.jpg"
    )

    testuj_krok_po_kroku(
        "tests/test_data/face_F.jpg"
    )

    testuj_krok_po_kroku(
        "tests/test_data/face_L.jpg"
    )

    testuj_krok_po_kroku(
        "tests/test_data/face_R.jpg"
    )

    testuj_krok_po_kroku(
        "tests/test_data/face_U.jpg"
    )