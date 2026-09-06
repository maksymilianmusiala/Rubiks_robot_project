const Alert = ({ type = 'error', children }) => {
    const isError = type === 'error';
    return (
        <div style={{
            backgroundColor: isError ? '#ffcccc' : '#e8f5e9',
            color: isError ? '#cc0000' : '#2e7d32',
            padding: '15px',
            borderRadius: '8px',
            marginBottom: '20px',
            textAlign: 'center',
            border: `1px solid ${isError ? '#ff9999' : '#a5d6a7'}`,
            fontWeight: '500'
        }}>
            {children}
        </div>
    );
};

export default Alert;