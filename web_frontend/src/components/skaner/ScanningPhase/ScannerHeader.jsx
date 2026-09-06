const styles = {
    header: { textAlign: 'center', marginBottom: '20px' },
    count: { color: '#0046AD' },
    instruction: { color: '#555', fontSize: '16px' },
    warning: { color: '#0046AD', fontWeight: 'bold' }
};

const ScannerHeader = ({ scannedCount, missingFaces = [] }) => (
    <div style={styles.header}>
        <h2>Scanned: <span style={styles.count}>{scannedCount}/6</span> faces</h2>
        <p style={styles.instruction}>
            Scan each face of the cube in random order. If there is a problem with scanning, you can rescan the face.
        </p>
        {missingFaces.length > 0 && (
            <p style={styles.warning}>
                Left: {missingFaces.join(', ')}
            </p>
        )}
    </div>
);

export default ScannerHeader;