import React from 'react';
import ResultHeader from './ResultHeader';
import SolutionSteps from './SolutionSteps';
import RobotControl from './RobotControl';

const ResultPhase = ({ scannedFaces, onSolve, isSolving, solutionMoves, onExecute, isExecuting }) => (
    <div style={{ textAlign: 'center' }}>
        <ResultHeader scannedFaces={scannedFaces} />
        
        <SolutionSteps solutionMoves={solutionMoves} />
        
        <RobotControl 
            onSolve={onSolve}
            isSolving={isSolving}
            solutionMoves={solutionMoves}
            onExecute={onExecute}
            isExecuting={isExecuting}
        />
    </div>
);

export default ResultPhase;