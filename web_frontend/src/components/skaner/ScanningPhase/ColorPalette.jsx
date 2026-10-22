import React from 'react';
import { getColorForLetter } from '../../../utils/colorMapper';
import Button from '../../ui/Button';

const PALETTE_COLORS = ['U', 'R', 'F', 'D', 'L', 'B'];

const ColorPalette = ({ activeBrush, setActiveBrush, scannedCount, onConfirm }) => {
    return (
        <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
            
            {/* 1. Rząd z kółkami pędzla */}
            <div style={{ display: 'flex', gap: '10px', marginTop: '20px', justifyContent: 'center', alignItems: 'center' }}>
                <span style={{ fontWeight: 'bold', color: '#555' }}>Brush: </span>
                {PALETTE_COLORS.map(letter => (
                    <button
                        key={letter}
                        onClick={() => setActiveBrush(letter)}
                        style={{
                            width: '35px', height: '35px', minWidth: '35px', minHeight: '35px', flexShrink: 0,
                            borderRadius: '50%',
                            backgroundColor: getColorForLetter(letter),
                            border: activeBrush === letter ? '3px solid #fff' : '2px solid transparent',
                            outline: activeBrush === letter ? '2px solid #000' : 'none',
                            transform: activeBrush === letter ? 'scale(1.1)' : 'scale(1)',
                            cursor: 'pointer',
                            padding: 0
                        }}
                        title={`Color: ${letter}`}
                    />
                ))}
            </div>

            {/* 2. Przycisk pojawia się pod pędzlem tylko przy 6 ściankach */}
            {scannedCount === 6 && (
                <div style={{ marginTop: '30px', marginBottom: '20px' }}>
                    <Button onClick={onConfirm} variant="primary">
                        Confirm
                    </Button>
                </div>
            )}
            
        </div>
    );
};

export default ColorPalette;