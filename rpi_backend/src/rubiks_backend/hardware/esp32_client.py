import httpx
from fastapi import HTTPException

# Adres mDNS robota - zdefiniowany w jednym miejscu
ESP32_URL = "http://esp32-actuator.local/execute"

async def send_moves_to_robot(moves: str):

    try:
        # Timeout 180s - czekamy na fizyczne ułożenie kostki
        async with httpx.AsyncClient(timeout=180.0) as client:
            response = await client.post(
                ESP32_URL,
                json={"moves": moves}
            )
            response.raise_for_status()
            
        return True
        
    except httpx.RequestError as e:
        print(f"Błąd sieci podczas łączenia z ESP32: {e}")
        raise HTTPException(status_code=500, detail="Nie można połączyć się z ESP32.")
        
    except httpx.HTTPStatusError as e:
        print(f"ESP32 zwróciło błąd: {e.response.text}")
        raise HTTPException(
            status_code=e.response.status_code, 
            detail=f"Błąd hardware'u: {e.response.text}"
        )