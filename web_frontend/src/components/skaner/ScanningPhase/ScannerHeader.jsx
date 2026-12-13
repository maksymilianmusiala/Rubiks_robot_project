const styles = {
    header: { textAlign: 'center', marginBottom: '20px' },
    count: { color: '#050505' },
    instruction: { color: '#555', fontSize: '16px' },
    warning: { color: '#030303', fontWeight: 'bold' }
};

const ScannerHeader = ({ scannedCount, missingFaces = [] }) => (
    <div style={styles.header}>
        <h2>Scanned: <span style={styles.count}>{scannedCount}/6</span> faces</h2>
        <p style={styles.instruction}>
            Scan each face of the cube in random order
        </p>
        {missingFaces.length > 0 && (
            <p style={styles.warning}>
                Left: {missingFaces.join(', ')}
            </p>
        )}
    </div>
);

export default ScannerHeader;