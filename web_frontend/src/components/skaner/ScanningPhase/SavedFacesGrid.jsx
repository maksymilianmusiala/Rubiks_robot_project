import CubeFaceGrid from "../../cube/CubeFaceGrid";
import { SCAN_ORDER } from '../../../hooks/useCubeScanner';

const styles = {
    savedSection: { marginTop: '40px', borderTop: '2px solid #ddd', paddingTop: '20px' },
    title: { 
        textAlign: 'center', 
        color: '#555', 
        fontSize: '16px', 
        fontWeight: 'normal',
        fontFamily: 'inherit', 
        marginBottom: '20px' 
    },
};

const SavedFacesGrid = ({ scannedFaces = {}, activeBrush, onSquareUpdate }) => {
    const facesCount = Object.keys(scannedFaces).length;
    
    if (facesCount === 0) return null;

    return (
        <div style={styles.savedSection}>
            <h3 style={styles.title}>Scanned faces (click a square to edit color):</h3>
            
            <div style={styles.gridContainer}>
                {SCAN_ORDER.map((letter) => (
                    scannedFaces[letter] && (
                        <CubeFaceGrid 
                            key={letter} 
                            faceColors={scannedFaces[letter]} 
                            label={`Face ${letter}`} 
                            onSquareClick={(squareIndex) => {
                                if (onSquareUpdate) {
                                    onSquareUpdate(letter, squareIndex, activeBrush);
                                }
                            }}
                        />
                    )
                ))}
            </div>
        </div>
    );
};

export default SavedFacesGrid;