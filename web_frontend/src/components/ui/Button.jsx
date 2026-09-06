const Button = ({ onClick, disabled, children, variant = 'primary' }) => {
    const getBgColor = () => {
        if (disabled) return '#ccc';
        if (variant === 'danger') return '#f44336';
        if (variant === 'secondary') return '#2196F3';
        return '#4CAF50'; // domyślny primary
    };

    return (
        <button
            onClick={onClick}
            disabled={disabled}
            style={{
                padding: '12px 24px',
                fontSize: '16px',
                fontWeight: 'bold',
                backgroundColor: getBgColor(),
                color: disabled ? '#666' : 'white',
                border: 'none',
                borderRadius: '8px',
                cursor: disabled ? 'not-allowed' : 'pointer',
                boxShadow: '0 4px 6px rgba(0,0,0,0.1)',
            }}
        >
            {children}
        </button>
    );
};

export default Button;