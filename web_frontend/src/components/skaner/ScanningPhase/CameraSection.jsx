import CameraView from '../CameraView';
import LoadingSpinner from '../../ui/LoadingSpinner';

const styles = {
    cameraSection: { display: 'flex', justifyContent: 'center', margin: '20px 0' },
    loadingBox: { minHeight: '200px', display: 'flex', alignItems: 'center' }
};

const CameraSection = ({ isProcessing, processImage }) => (
    <div style={styles.cameraSection}>
        {isProcessing ? (
            <div style={styles.loadingBox}>
                <LoadingSpinner text="Processing image..." />
            </div>
        ) : (
            <CameraView onCapture={processImage} />
        )}
    </div>
);

export default CameraSection;