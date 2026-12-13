import React from 'react';
import Button from '../../ui/Button';
import LoadingSpinner from '../../ui/LoadingSpinner';

// NOWOŚĆ 1: Dodaliśmy 'executeSuccess' do listy argumentów
const RobotControl = ({ onSolve, isSolving, solutionMoves, onExecute, isExecuting, executeSuccess }) => {
    
    // jeśli robot skończył układac:
    if (executeSuccess) {
        return (
            <div div style={{ marginTop: '30px', padding: '20px', backgroundColor: '#e5ffe5', borderRadius: '8px' }}>
                <h2 style={{ color: '#008c10', margin: '0 0 10px 0' }}>Success!</h2>
                <p style={{ color: '#000000', fontSize: '18px', fontWeight: '500', margin: 0 }}>
                    Data is sent successfully to the robot.
                </p>
            </div>
        );
    }

    // jesli robot jeszcze nie układał, albo jest w trakcie układania:
    return (
        <div style={{ display: 'flex', justifyContent: 'center', gap: '20px', marginTop: '30px', minHeight: '80px', alignItems: 'center' }}>
            
            {/* {isSolving ? (
                <LoadingSpinner text="Looking for optimal solution..." />
            ) : (
                <Button onClick={onSolve} disabled={solutionMoves !== null} variant="primary">
                    2. Solve
                </Button>
            )} */}

            {solutionMoves && !isSolving && (
                isExecuting ? (
                    // Zmiana tekstu: informujemy użytkownika, że teraz długo czekamy na fizycznego robota
                    <LoadingSpinner text="Solving in progress! Waiting for hardware..." />
                ) : (
                    <Button onClick={onExecute} variant="primary">
                        Start Robot
                    </Button>
                )
            )}
        </div>
    );
};

export default RobotControl;