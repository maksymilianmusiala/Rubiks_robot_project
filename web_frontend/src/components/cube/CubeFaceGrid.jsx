import { getColorForLetter } from '../../utils/colorMapper';

const CubeFaceGrid = ({ faceColors, label, onSquareClick }) => {
    // faceColors to tablica 9 liter np. ['U', 'U', 'R', 'D', 'F', 'L', 'U', 'B', 'B']
    const colors = faceColors && faceColors.length === 9 
        ? faceColors 
        : Array(9).fill('EMPTY');

    return (
        <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', margin: '10px' }}>

            {label && <h4 style={{ marginBottom: '8px', color: '#555' }}>{label}</h4>}
            
            <div style={{
                display: 'grid',
                gridTemplateColumns: 'repeat(3, 40px)',
                gridTemplateRows: 'repeat(3, 40px)',   
                gap: '2px',                             
                backgroundColor: '#000',              
                padding: '4px',
                borderRadius: '4px'
            }}>
                {colors.map((letter, index) => (
                    <div 
                        key={index}
                        // Wywołujemy funkcję tylko wtedy, gdy została przekazana w propsach
                        onClick={() => onSquareClick && onSquareClick(index)}
                        style={{
                            backgroundColor: getColorForLetter(letter),
                            width: '100%',
                            height: '100%',
                            borderRadius: '2px',
                            boxShadow: 'inset 0 0 4px rgba(0,0,0,0.2)',
                            // Zmiana kursora podpowiada użytkownikowi, że element jest klikalny
                            cursor: onSquareClick ? 'pointer' : 'default'
                        }}
                    />
                ))}
            </div>
        </div>
    );
};

export default CubeFaceGrid;