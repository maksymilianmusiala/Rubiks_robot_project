const LoadingSpinner = ({ text = "Przetwarzanie..." }) => (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: '15px', margin: '20px 0' }}>
        <div style={{
            width: '40px', height: '40px',
            border: '4px solid #f3f3f3', borderTop: '4px solid #0046AD',
            borderRadius: '50%', animation: 'spin 1s linear infinite'
        }} />
        <span style={{ color: '#555', fontSize: '18px', fontWeight: 'bold' }}>{text}</span>
        <style>{`@keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }`}</style>
    </div>
);

export default LoadingSpinner;