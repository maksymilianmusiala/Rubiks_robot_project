import React from 'react';
import Button from '../../ui/Button';
import LoadingSpinner from '../../ui/LoadingSpinner';

const RobotControl = ({ onSolve, isSolving, solutionMoves, onExecute, isExecuting }) => (
    <div style={{ display: 'flex', justifyContent: 'center', gap: '20px', marginTop: '30px', minHeight: '80px', alignItems: 'center' }}>
        
        {isSolving ? (
            <LoadingSpinner text="Looking for optimal solution..." />
        ) : (
            <Button onClick={onSolve} disabled={solutionMoves !== null} variant="primary">
                1. Solve
            </Button>
        )}

        
        {solutionMoves && !isSolving && (
            isExecuting ? (
                <LoadingSpinner text="Sending instructions to ESP32..." />
            ) : (
                <Button onClick={onExecute} variant="primary">
                    2. Start Robot
                </Button>
            )
        )}
    </div>
);

export default RobotControl;