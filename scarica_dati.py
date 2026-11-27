"""Scarica il manuale pubblico di esempio e la voce italiana di Piper."""
import subprocess
import sys
import urllib.request

import config

MANUALE = "https://www.vaqua.it/media/trsbn1js/libretto-chef-s-home-it.pdf"

config.MANUALI_DIR.mkdir(exist_ok=True)
dest = config.MANUALI_DIR / "chefs-home-it.pdf"
if not dest.exists():
    urllib.request.urlretrieve(MANUALE, dest)
print("Manuale:", dest)

config.VOCI_DIR.mkdir(exist_ok=True)
subprocess.run([sys.executable, "-m", "piper.download_voices", config.PIPER_VOICE,
                "--download-dir", str(config.VOCI_DIR)], check=True)
print("Voce:", config.VOCI_DIR / f"{config.PIPER_VOICE}.onnx")
