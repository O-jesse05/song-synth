import librosa
import numpy as np

def detect_f0(audio: np.array, sr: int):
    # return (f0 array, voiced mask)
    f0, voiced_flag, _ = librosa.pyin(
        audio, 
        fmin = librosa.note_to_hz("C2"), # ~65 Hz
        fmax = librosa.note_to_hz("C7"), # ~2093 Hz
        sr = sr,
    )
    voiced = voiced_flag & ~np.isnan(f0)
    return f0, voiced