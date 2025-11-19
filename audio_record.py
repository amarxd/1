import os
from datetime import datetime

def record_audio(duration=5, sample_rate=44100):
    try:
        import sounddevice as sd
        import soundfile as sf
    except OSError:
        return None
    
    os.makedirs('data/audio', exist_ok=True)
    
    try:
        audio_data = sd.rec(int(duration * sample_rate), 
                           samplerate=sample_rate, 
                           channels=1, 
                           dtype='float32')
        sd.wait()
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"data/audio/audio_recording_{timestamp}.wav"
        
        sf.write(filename, audio_data, sample_rate)
        
        return filename
    except Exception as e:
        print(f"Error recording audio: {e}")
        return None

def is_audio_available():
    try:
        import sounddevice
        return True
    except (ImportError, OSError):
        return False
