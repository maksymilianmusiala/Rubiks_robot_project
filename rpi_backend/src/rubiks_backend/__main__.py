import os
import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware


from rubiks_backend.api.routes import router as api_router

# Inicjalizacja głównej aplikacji
app = FastAPI(title="Rubik's Robot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Zezwala na połączenia z każdego adresu
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")

@app.get("/")
async def serve_index():
    index_path = os.path.join(STATIC_DIR, "index.html")
    if not os.path.exists(index_path):
        return {"error": "Brak pliku index.html w folderze static!"}
    return FileResponse(index_path)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


if __name__ == "__main__":
    # Odpalamy serwer na porcie 8000, dostępnym dla każdego urządzenia w sieci WiFi (0.0.0.0)
    print("Uruchamianie serwera FastAPI...")
    uvicorn.run("rubiks_backend.__main__:app", host="0.0.0.0", port=8001, reload=True)