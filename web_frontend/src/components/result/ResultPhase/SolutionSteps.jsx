import React from 'react';

const SolutionSteps = ({ solutionMoves }) => {
    if (!solutionMoves) return null;

    return (
        <div style={{ marginTop: '30px', padding: '20px', backgroundColor: '#e5ffe5', borderRadius: '8px' }}>
            <h3 style={{ color: '#008c10', margin: '0 0 10px 0' }}>Moves sequence:</h3>
            <p style={{ fontSize: '24px', fontWeight: 'bold', margin: '0', letterSpacing: '2px' }}>
                {solutionMoves}
            </p>
        </div>
    );
};

export default SolutionSteps;