"""Impostazioni comuni del progetto."""
from pathlib import Path

BASE_DIR = Path(__file__).parent
MANUALI_DIR = BASE_DIR / "manuali"      # PDF da indicizzare
DB_DIR = BASE_DIR / "db"                # database vettoriale ChromaDB
VOCI_DIR = BASE_DIR / "voci"            # modelli vocali Piper

COLLECTION = "manuali"
EMBED_MODEL = "bge-m3"                  # ollama pull bge-m3
LLM_MODEL = "qwen3:8b"                  # ollama pull qwen3:8b
WHISPER_MODEL = "small"                 # "medium" se la RTX 3070 regge bene
PIPER_VOICE = "it_IT-paola-medium"

CHUNK_SIZE = 800                        # caratteri per pezzo
CHUNK_OVERLAP = 150
TOP_K = 4                               # quanti pezzi passare al modello
