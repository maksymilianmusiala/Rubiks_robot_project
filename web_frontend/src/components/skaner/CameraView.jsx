import { useRef, useEffect, useState } from 'react';
import Button from '../ui/Button';

const CameraView = ({ onCapture }) => {
    // references to the video and canvas elements
    const videoRef = useRef(null);
    const canvasRef = useRef(null);
    const [hasError, setHasError] = useState(false);

    useEffect(() => {
        let currentStream;

        const startCamera = async () => {
            try {
                // request access to the user's camera
                const stream = await navigator.mediaDevices.getUserMedia({
                    video: { facingMode: 'environment' }
                });
                
                currentStream = stream;
                
                // Podpinamy strumień wideo pod nasz element <video>
                if (videoRef.current) {
                    videoRef.current.srcObject = stream;
                }
            } catch (err) {
                console.error("Błąd dostępu do kamery: ", err);
                setHasError(true);
            }
        };

        startCamera();

        // cleanup
        return () => {
            if (currentStream) {
                currentStream.getTracks().forEach(track => track.stop());
            }
        };
    }, []);

    const handleCapture = () => {
        const video = videoRef.current;
        const canvas = canvasRef.current;
        
        if (video && canvas) {
            
            canvas.width = video.videoWidth;
            canvas.height = video.videoHeight;
            
            
            const context = canvas.getContext('2d');
            context.drawImage(video, 0, 0, canvas.width, canvas.height);
            
            // painting to byte array and sending to parent
            canvas.toBlob((blob) => {
                if (blob) {
                    onCapture(blob); 
                }
            }, 'image/jpeg', 0.9);
        }
    };

    return (
        <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
            {hasError ? (
                <p style={{ color: 'red' }}>Błąd: Zezwól przeglądarce na dostęp do kamery!</p>
            ) : (
                <>
                    <video 
                        ref={videoRef} 
                        autoPlay 
                        playsInline 
                        style={{ width: '100%', maxWidth: '400px', borderRadius: '8px', backgroundColor: '#000' }}
                    />
                    
                    <canvas ref={canvasRef} style={{ display: 'none' }} />
                    
                    <div style={{ textAlign: 'center', marginTop: '15px' }}>
                        <Button onClick={handleCapture} variant="secondary">
                            Capture
                        </Button>
                    </div>
                </>
            )}
        </div>
    );
};

export default CameraView;