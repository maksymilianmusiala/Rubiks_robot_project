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

// src/services/api.js

export const solveCube = async (facesData) => {
    const { API_BASE_URL } = await import('../utils/config'); 

    const response = await fetch(`${API_BASE_URL}/solve`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ faces: facesData }) 
    });

    if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Unknown error occurred while solving the cube.');
    }

    return await response.json();
};

export const executeOnRobot = async (movesString) => {
    const { API_BASE_URL } = await import('../utils/config'); 

    const response = await fetch(`${API_BASE_URL}/execute`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        // send the moves as a JSON string in the request body
        body: JSON.stringify({ moves: movesString }) 
    });

    if (!response.ok) {
        throw new Error('Error executing moves on robot: ' + response.statusText);
    }

    return await response.json();
};