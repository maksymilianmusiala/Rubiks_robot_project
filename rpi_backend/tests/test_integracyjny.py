import os
import sys
import glob

# Automatyczne dodanie folderu 'src' do ścieżki
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "src"))

from rubiks_backend.core.vision import vision_processor
from rubiks_backend.core.ml_model import color_classifier
from rubiks_backend.core.solver import cube_solver

KOLEJNOSC_SCIAN = ['U', 'R', 'F', 'D', 'L', 'B']

def uruchom_test_integracyjny():
    katalog_zdjec = os.path.join(os.path.dirname(__file__), "test_data")
    twarze = {}
    
    print("Rozpoczynam test integracyjny...\n")
    
    for sciana in KOLEJNOSC_SCIAN:
        wzorzec = os.path.join(katalog_zdjec, f"face_{sciana}.*")
        znalezione = glob.glob(wzorzec)
        
        if not znalezione:
            print(f"BŁĄD: Brakuje zdjęcia dla ściany '{sciana}' w folderze test_data!")
            return
        
        sciezka_zdjecia = znalezione[0]
        print(f"[{sciana}] Przetwarzanie: {os.path.basename(sciezka_zdjecia)}")
        
        # Symulacja odebrania pliku przez API
        with open(sciezka_zdjecia, "rb") as plik:
            bajty_zdjecia = plik.read()
        
        try:
            wyciete_klocki = vision_processor.analizuj_zdjecie(bajty_zdjecia)
            
            kolory_sciany = ""
            for klocek in wyciete_klocki:
                litera = color_classifier.predict_kociemba_face(klocek)
                kolory_sciany += litera
                
            print(f" -> Rozpoznano: {kolory_sciany}")
            
            twarze[sciana] = kolory_sciany 
            
        except Exception as e:
            print(f" -> BŁĄD przetwarzania ściany: {e}")
            return

    print("\n" + "="*50)
    print(f"SŁOWNIK ŚCIAN WYSYŁANY DO SOLVERA: \n{twarze}")
    print("="*50 + "\n")
    
    print("Wysyłam dane do Solvera z auto-orientacją...")
    try:
        wynik = cube_solver.rozwiaz_z_auto_orientacja(twarze)
        
        print("\nSUKCES! Kostka została automatycznie skalibrowana i rozwiązana!")
        print(f"Stan kostki: {wynik['zbudowany_string']}")
        print(f"\n>>> SEKWENCJA RUCHÓW ROBOTA: {wynik['ruchy']} <<<")
    except Exception as e:
        print(f"BŁĄD KOCIEMBY: {e}")

if __name__ == "__main__":
    uruchom_test_integracyjny()