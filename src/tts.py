import os
import subprocess
from src.config import WORDS_DIR

def get_word_audio(word: str) -> str:
    # Return pathe to WAV for word. Sythsesise if missing
    path = os.path.join(WORDS_DIR, f"{word}.wav")
    if os.path.exists(path):
        return path

    #piper TTS - pipe text to model write WAV
    subprocess.run(
        ["piper", "--model", "en_US_lessac-medium.onnx", "--output_file", path],
        input = word.encode(),
        check = True,
    )
    return path