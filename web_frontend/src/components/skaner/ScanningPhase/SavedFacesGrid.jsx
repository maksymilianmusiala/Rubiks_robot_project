import CubeFaceGrid from "../../cube/CubeFaceGrid";
import { SCAN_ORDER } from '../../../hooks/useCubeScanner';

const styles = {
    savedSection: { marginTop: '40px', borderTop: '2px solid #ddd', paddingTop: '20px' },
    title: { textAlign: 'center', color: '#555', fontSize: '16px', marginBottom: '20px' },
    gridContainer: { 
        display: 'flex', 
        flexWrap: 'wrap', 
        justifyContent: 'center', 
        gap: '15px', 
        transform: 'scale(0.85)', 
        transformOrigin: 'top center' 
    }
};

const SavedFacesGrid = ({ scannedFaces = {} }) => {
    if (Object.keys(scannedFaces).length === 0) return null;

    return (
        <div style={styles.savedSection}>
            <h3 style={styles.title}>Saved Faces:</h3>
            <div style={styles.gridContainer}>
                {SCAN_ORDER.map((letter) => (
                    scannedFaces[letter] && (
                        <CubeFaceGrid 
                            key={letter} 
                            faceColors={scannedFaces[letter]} 
                            label={`Face ${letter}`} 
                        />
                    )
                ))}
            </div>
        </div>
    );
};

export default SavedFacesGrid;