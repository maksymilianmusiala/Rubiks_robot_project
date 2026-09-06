import ScannerHeader from './ScannerHeader';
import CameraSection from './CameraSection';
import SavedFacesGrid from './SavedFacesGrid';
import { SCAN_ORDER } from '../../../hooks/useCubeScanner';

const ScanningPhase = ({ scannedCount, isProcessing, processImage, scannedFaces }) => {
    const missingFaces = SCAN_ORDER.filter(letter => !scannedFaces[letter]);

    return (
        <div>
            <ScannerHeader 
                scannedCount={scannedCount} 
                missingFaces={missingFaces} 
            />
            <CameraSection 
                isProcessing={isProcessing} 
                processImage={processImage} 
            />
            <SavedFacesGrid 
                scannedFaces={scannedFaces} 
            />
        </div>
    );
};

export default ScanningPhase;