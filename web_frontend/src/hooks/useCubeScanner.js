import { useState } from 'react';

export const FACE_NAMES = {
    U: 'Górna', R: 'Prawa', F: 'Przednia', 
    D: 'Dolna', L: 'Lewa', B: 'Tylna'
};


export const SCAN_ORDER = ['U', 'R', 'F', 'D', 'L', 'B'];

export const useCubeScanner = () => {
    // we can easily overwrite the scanned face if the user takes a new picture of the same face
    const [scannedFaces, setScannedFaces] = useState({});
    const [isProcessing, setIsProcessing] = useState(false);
    const [error, setError] = useState(null);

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
            const colors = data.colors; // eg  ['U', 'R', 'D', 'F', 'U', 'B', 'L', 'D', 'R']
            
            // 4 element is always the center piece, which determines the face letter (U, R, F, D, L, B)
            const centerPiece = colors[4];

            if (!SCAN_ORDER.includes(centerPiece)) {
                throw new Error(`Model returned an invalid color for some piece. Please try again with a clearer picture.`);
            }

            // save or overwrite the scanned face in the state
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

    const resetScanner = () => {
        setScannedFaces({});
        setError(null);
    };

    // Zliczamy, ile unikalnych ścian udało się zapisać
    const scannedCount = Object.keys(scannedFaces).length;
    const isScanComplete = scannedCount === 6;

    return {
        scannedFaces,
        isProcessing,
        error,
        isScanComplete,
        scannedCount,
        processImage,
        resetScanner
    };
};