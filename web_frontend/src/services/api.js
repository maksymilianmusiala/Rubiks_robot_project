import { API_BASE_URL } from '../utils/config';

export const uploadFaceImage = async (imageBlob) => {
    
    const formData = new FormData();
    formData.append('file', imageBlob, 'face.jpg');

    const response = await fetch(`${API_BASE_URL}/process-face`, {
        method: 'POST',
        body: formData,
    });
    
    if (!response.ok) {
        throw new Error(`Błąd AI: ${response.statusText}`);
    }
    return await response.json(); // Oczekujemy np. { "colors": ["U", "U", "R"...] }
};

export const solveCube = async (facesDict) => {
    const response = await fetch(`${API_BASE_URL}/solve`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(facesDict),
    });
    
    if (!response.ok) {
        throw new Error('Nie udało się wyliczyć rozwiązania.');
    }
    return await response.json();
};

export const executeMoves = async (movesString) => {
    const response = await fetch(`${API_BASE_URL}/execute`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ moves: movesString }),
    });
    
    if (!response.ok) {
        throw new Error('Błąd wysyłania komend do robota.');
    }
    return await response.json();
};