"""Voce in testo (faster-whisper) e testo in voce (Piper), tutto in locale."""
import os
import sys
import tempfile
import wave
from pathlib import Path

import config

# Windows: rende visibili le DLL CUDA installate con pip (nvidia-cublas-cu12, nvidia-cudnn-cu12)
if sys.platform == "win32":
    for _bin in (Path(sys.prefix) / "Lib" / "site-packages" / "nvidia").glob("*/bin"):
        os.add_dll_directory(str(_bin))
        os.environ["PATH"] = str(_bin) + os.pathsep + os.environ["PATH"]

_whisper = None
_piper = None


def _trascrivi(audio_path: str) -> str:
    segments, _ = _whisper.transcribe(audio_path, language="it")
    return " ".join(s.text.strip() for s in segments)


def transcribe(audio_path: str) -> str:
    global _whisper
    from faster_whisper import WhisperModel
    if _whisper is None:
        try:
            _whisper = WhisperModel(config.WHISPER_MODEL, device="cuda", compute_type="float16")
        except Exception:  # niente GPU/CUDA: si va su CPU
            _whisper = WhisperModel(config.WHISPER_MODEL, device="cpu", compute_type="int8")
    try:
        return _trascrivi(audio_path)
    except RuntimeError as e:  # mancano le librerie CUDA: ripiego su CPU
        print("GPU non disponibile per Whisper, uso la CPU:", e)
        _whisper = WhisperModel(config.WHISPER_MODEL, device="cpu", compute_type="int8")
        return _trascrivi(audio_path)


def speak(text: str) -> str:
    """Restituisce il percorso di un file WAV con il testo letto in italiano."""
    global _piper
    if _piper is None:
        from piper import PiperVoice
        _piper = PiperVoice.load(config.VOCI_DIR / f"{config.PIPER_VOICE}.onnx")
    out = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name
    with wave.open(out, "wb") as wav:
        _piper.synthesize_wav(text, wav)
    return out
