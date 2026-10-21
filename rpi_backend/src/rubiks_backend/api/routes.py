from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel

from typing import Dict, List

# Importujemy nasze globalne instancje z folderu core
from rubiks_backend.core.vision import vision_processor
from rubiks_backend.core.ml_model import color_classifier
from rubiks_backend.core.solver import cube_solver
from rubiks_backend.hardware import esp32_client

#  router
router = APIRouter()

###########################################################################
class SolveRequest(BaseModel):
    # Oczekujemy słownika, np. {"U": "DBDFUBURF", "R": "FRBLRBRRR", ...}
    faces: Dict[str, str]

class ExecuteRequest(BaseModel):
    # Oczekujemy sekwencji ruchów, np. "R U2 F L"
    moves: str
###########################################################################
# --- ENDPOINTY ---

@router.post("/process-face")
async def process_face(file: UploadFile = File(...)):
    """Przyjmuje zdjęcie jednej ściany, wycina 9 kwadratów i rozpoznaje ich kolory."""
    try:
        image_bytes = await file.read()
        
        # 1. Wizja 
        wyciete_klocki = vision_processor.analizuj_zdjecie(image_bytes)
        
        # 2. ML
        rozpoznane_kolory = []
        for klocek in wyciete_klocki:
            litera = color_classifier.predict_kociemba_face(klocek)
            rozpoznane_kolory.append(litera)
            
        # Zwracamy tablicę 9 liter
        return {"colors": rozpoznane_kolory}
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/solve")
async def solve_cube(request: SolveRequest):
    """Przyjmuje 6 zczytanych ścian, kalibruje orientację kamer i wylicza ruchy."""
    try:
        wynik = cube_solver.rozwiaz_z_auto_orientacja(request.faces)
        return wynik # Zwraca {"ruchy": "...", "zbudowany_string": "...", "korekta_obrotow": ...}
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/execute")
async def execute_moves(request: ExecuteRequest):
    """Wysyła wyliczoną sekwencję ruchów do mikrokontrolera ESP32."""
    print(f"Wysyłam ruchy do robota: {request.moves}")
    
    # Przekazujemy brudną robotę do modułu hardware
    await esp32_client.send_moves_to_robot(request.moves)
    
    # Jeśli program dotarł tutaj, to znaczy, że ESP32 skończyło bez błędu
    return {"status": "success", "message": "Kostka ułożona pomyślnie!"}