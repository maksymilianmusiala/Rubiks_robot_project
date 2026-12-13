import { useState } from 'react';
import { solveCube, executeOnRobot } from './services/api';
import { useCubeScanner } from './hooks/useCubeScanner';

// --- IMPORTY MODUŁÓW
import ScanningPhase from './components/skaner/ScanningPhase';
import ResultPhase from './components/result/ResultPhase';
import Alert from './components/ui/Alert';
import Button from './components/ui/Button';

function App() {
    const scanner = useCubeScanner();
    
    const [isSolving, setIsSolving] = useState(false);
    const [solutionMoves, setSolutionMoves] = useState(null);
    const [isExecuting, setIsExecuting] = useState(false);
    
    const [actionError, setActionError] = useState(null);
    
    const [executeSuccess, setExecuteSuccess] = useState(false);

    const handleSolve = async () => {
        setIsSolving(true);
        setSolutionMoves(null);
        setActionError(null);
        setExecuteSuccess(false); 

        try {
            const formattedFaces = {};
            for (const face of Object.keys(scanner.scannedFaces)) {
                formattedFaces[face] = scanner.scannedFaces[face].join('');
            }
            const response = await solveCube(formattedFaces);
            setSolutionMoves(response.ruchy);
        } catch (err) {
            setActionError(`Algorithm Error. Colors might have been misread. Click "Start over" below and try again.`);
        } finally {
            setIsSolving(false);
        }
    };


    const handleConfirmAndSolve = () => {
        scanner.confirmScan(); // Przełącza ekran na ResultPhase
        handleSolve();         // Natychmiast wysyła zapytanie do algorytmu
    };

    const handleExecute = async () => {
        setIsExecuting(true);
        setActionError(null);
        setExecuteSuccess(false); 
        
        try {
            await executeOnRobot(solutionMoves);
            setExecuteSuccess(true);
        } catch (err) {
            setActionError(`Hardware Error: ${err.message}`);
        } finally {
            setIsExecuting(false);
        }
    };

    const handleReset = () => {
        scanner.resetScanner();
        setSolutionMoves(null);
        setActionError(null);
        setExecuteSuccess(false); 
    };

    // =======================================================
    // MAIN RENDERING LOGIC
    // =======================================================
    return (
        <div style={{ maxWidth: '800px', margin: '0 auto', padding: '20px', fontFamily: "'Poppins', sans-serif" }}>
            <h1 style={{ textAlign: 'center' }}>Rubik's Cube Solver - Control panel</h1>
            
            {scanner.error && <Alert type="error">{scanner.error}</Alert>}
            
            {actionError && <Alert type="error">{actionError}</Alert>}

            {!scanner.isScanComplete ? (
                // --- ZMIANA TUTAJ: Nadpisujemy domyślne confirmScan naszą nową funkcją ---
                <ScanningPhase {...scanner} confirmScan={handleConfirmAndSolve} />
            ) : (
                <ResultPhase 
                    scannedFaces={scanner.scannedFaces} 
                    onSolve={handleSolve} 
                    isSolving={isSolving}
                    solutionMoves={solutionMoves}
                    onExecute={handleExecute}
                    isExecuting={isExecuting}
                    executeSuccess={executeSuccess}
                />
            )}

            <div style={{ textAlign: 'center', marginTop: '40px', paddingTop: '20px', borderTop: '1px solid #eee' }}>
                <Button onClick={handleReset} variant="primary">
                    Start over
                </Button>
            </div>
        </div>
    );
}

export default App;