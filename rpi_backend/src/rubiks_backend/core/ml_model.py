import os
import cv2
import numpy as np
import joblib

# Dynamiczne ustalanie ścieżki do modelu
# __file__ wskazuje na ml_model.py w folderze 'core'. 
# Cofamy się o jeden poziom wyżej (do 'rubiks_backend') i wchodzimy do 'models'.
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "knn_color_model.pkl")

# ==========================================
# KONFIGURACJA KOCIEMBY (Tłumaczenie kolorów)
# ==========================================
# Słownik zamieniający nazwy kolorów na litery ścian używane przez algorytm Kociemby (U, R, F, D, L, B).
# na litery ścian używane przez algorytm Kociemby (U, R, F, D, L, B).
COLOR_TO_FACE = {
    'white': 'U',   # Up (Góra)
    'yellow': 'D',  # Down (Dół)
    'green': 'F',   # Front (Przód)
    'blue': 'B',    # Back (Tył)
    'red': 'R',     # Right (Prawo)
    'orange': 'L'   # Left (Lewo)
}

class ColorClassifier:
    def __init__(self):
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(f"Błąd: Nie znaleziono modelu w ścieżce {MODEL_PATH}")
            
        # Wczytujemy model tylko raz przy starcie aplikacji (oszczędza to CPU i czas)
        self.model = joblib.load(MODEL_PATH)

    def extract_features(self, image):
        """Pobiera zdjęcie jednego wyciętego kwadratu i zwraca tablicę 3 cech (H, S, V)."""
        # Konwersja na przestrzeń barw HSV
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        
        # Wyciągamy medianę (odporną na szumy i odbicia światła)
        h = np.median(hsv[:, :, 0])
        s = np.median(hsv[:, :, 1])
        v = np.median(hsv[:, :, 2])
        
        # Format wymagany przez scikit-learn to tablica 2D
        return np.array([[h, s, v]])

    def predict_color(self, image):
        """Rozpoznaje kolor na zdjęciu z OpenCV i zwraca jego nazwę (np. 'red')."""
        features = self.extract_features(image)
        # model.predict zwraca listę predykcji, pobieramy pierwszą pozycję [0]
        color_name = self.model.predict(features)[0]
        return color_name
        
    def predict_kociemba_face(self, image):
        """Rozpoznaje kolor na zdjęciu i automatycznie tłumaczy go na literę dla Kociemby."""
        color_name = self.predict_color(image)
        
        if color_name not in COLOR_TO_FACE:
            raise ValueError(f"Rozpoznano nieznany kolor: '{color_name}'. Brak przypisania w słowniku KOCIEMBA!")
            
        return COLOR_TO_FACE[color_name]

# Tworzymy globalną instancję (Singleton), którą będziemy importować w innych plikach.
# Dzięki temu aplikacja nie wczytuje z dysku pliku .pkl przy każdym zdjęciu.
color_classifier = ColorClassifier()