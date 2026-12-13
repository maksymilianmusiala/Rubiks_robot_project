import React from 'react';
import Alert from '../../ui/Alert';
import CubeFaceGrid from '../../cube/CubeFaceGrid';

const ResultHeader = ({ scannedFaces }) => (
    <>  
        <div style={{ display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: '15px' }}>
            {Object.entries(scannedFaces).map(([letter, colors]) => (
                <CubeFaceGrid key={letter} faceColors={colors} label={`Face ${letter}`} />
            ))}
        </div>
    </>
);

export default ResultHeader;