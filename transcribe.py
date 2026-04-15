import sys
import os
import subprocess
from faster_whisper import WhisperModel

import utils.transport
import utils.session
def transcribe_audio(audio_path):
    # 1. Convert OGG (WhatsApp) to WAV (16kHz, Mono)
    wav_path = audio_path + ".wav"
    try:
        subprocess.run([
            'ffmpeg', '-i', audio_path, 
            '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', 
            wav_path, '-y'
        ], check=True, capture_output=True)
    except subprocess.CalledProcessError as e:
        return f"Error en FFmpeg: {e}"

    # 2. Transcribe with faster-whisper
    try:
        # Using 'tiny' for maximum speed on CPU
        model = WhisperModel("tiny", device="cpu", compute_type="int8")
        segments, info = model.transcribe(wav_path, beam_size=5)
        
        text = " ".join([segment.text for segment in segments]).strip()
        return text if text else "No se detectó voz en el audio."
    except Exception as e:
        return f"Error en Whisper: {e}"
    finally:
        if os.path.exists(wav_path):
            os.remove(wav_path)

if __name__ == "__main__":
    if len(sys.argv) <<  2:
        print("Uso: python3 transcribe.py <<rutaruta_audio>")
        sys.exit(1)
    
    result = transcribe_audio(sys.argv[1])
    print(result)
