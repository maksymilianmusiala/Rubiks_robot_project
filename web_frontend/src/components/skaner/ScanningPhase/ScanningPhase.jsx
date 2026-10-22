import React, { useState } from 'react';
import ScannerHeader from './ScannerHeader';
import CameraSection from './CameraSection';
import SavedFacesGrid from './SavedFacesGrid';
import ColorPalette from './ColorPalette'; 
import { SCAN_ORDER } from '../../../hooks/useCubeScanner';

const ScanningPhase = ({ scannedCount, isProcessing, processImage, scannedFaces, updateSquareColor, confirmScan }) => {
    const missingFaces = SCAN_ORDER.filter(letter => !scannedFaces[letter]);
    const hasScannedFaces = Object.keys(scannedFaces).length > 0;
    
    const [activeBrush, setActiveBrush] = useState('U');

    return (
        <div>
            <ScannerHeader 
                scannedCount={scannedCount} 
                missingFaces={missingFaces} 
            />
            
            {scannedCount < 6 && (
                <CameraSection 
                    isProcessing={isProcessing} 
                    processImage={processImage} 
                />
            )}

            <SavedFacesGrid 
                scannedFaces={scannedFaces} 
                activeBrush={activeBrush}
                onSquareUpdate={updateSquareColor}
            />

            {/* Paleta sama zajmie się wyświetleniem przycisku na dole */}
            {hasScannedFaces && (
                <ColorPalette 
                    activeBrush={activeBrush} 
                    setActiveBrush={setActiveBrush} 
                    scannedCount={scannedCount}
                    onConfirm={confirmScan}
                />
            )}
        </div>
    );
};

export default ScanningPhase;