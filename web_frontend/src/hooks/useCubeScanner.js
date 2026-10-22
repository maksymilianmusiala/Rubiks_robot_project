import { useState } from 'react';

export const FACE_NAMES = {
    U: 'Górna', R: 'Prawa', F: 'Przednia', 
    D: 'Dolna', L: 'Lewa', B: 'Tylna'
};

export const SCAN_ORDER = ['U', 'R', 'F', 'D', 'L', 'B'];

export const useCubeScanner = () => {
    const [scannedFaces, setScannedFaces] = useState({});
    const [isProcessing, setIsProcessing] = useState(false);
    const [error, setError] = useState(null);
    
    // NOWOŚĆ: Stan określający, czy użytkownik zatwierdził ułożenie
    const [isScanComplete, setIsScanComplete] = useState(false);

    const processImage = async (imageBlob) => {
        setIsProcessing(true);
        setError(null);
        
        try {
            const { API_BASE_URL } = await import('../utils/config');
            const formData = new FormData();
            formData.append('file', imageBlob);

            const response = await fetch(`${API_BASE_URL}/process-face`, {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                throw new Error('No cube detected in the image. Please try again with a clearer picture.');
            }

            const data = await response.json();
            const colors = data.colors;
            
            const centerPiece = colors[4];

            if (!SCAN_ORDER.includes(centerPiece)) {
                throw new Error(`Model returned an invalid color for some piece. Please try again with a clearer picture.`);
            }

            setScannedFaces(prev => ({
                ...prev,
                [centerPiece]: colors
            }));

        } catch (err) {
            setError(err.message);
        } finally {
            setIsProcessing(false);
        }
    };

    const updateSquareColor = (faceLetter, squareIndex, newColorLetter) => {
        if (squareIndex === 4) return;

        setScannedFaces(prev => {
            if (!prev[faceLetter]) return prev;

            const updatedFaces = { ...prev };
            const updatedFaceColors = [...updatedFaces[faceLetter]];
            
            updatedFaceColors[squareIndex] = newColorLetter;
            updatedFaces[faceLetter] = updatedFaceColors;
            
            return updatedFaces;
        });
    };

    // NOWA FUNKCJA: Ręczne zatwierdzenie skanowania
    const confirmScan = () => {
        if (Object.keys(scannedFaces).length === 6) {
            setIsScanComplete(true);
        }
    };

    const resetScanner = () => {
        setScannedFaces({});
        setError(null);
        setIsScanComplete(false); // NOWOŚĆ: Resetujemy też flagę zatwierdzenia
    };

    const scannedCount = Object.keys(scannedFaces).length;
    // USUNIĘTO: sztywne przypisanie const isScanComplete = scannedCount === 6;

    return {
        scannedFaces,
        isProcessing,
        error,
        isScanComplete,
        scannedCount,
        processImage,
        updateSquareColor, 
        confirmScan, // <-- NOWOŚĆ: Zwracamy funkcję do przycisku
        resetScanner
    };
};