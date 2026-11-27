# Voice Assistant for Technical Manuals

Ask a question out loud ("how do I reset the OIL alarm?"): the assistant searches your PDF manuals and reads the answer back to you in Italian, citing the page it came from. Everything runs locally: no cloud, no costs, and the manuals never leave your PC.

| Component | Tool |
|---|---|
| Speech to text | faster-whisper |
| Manual search (RAG) | pypdf + bge-m3 embeddings (Ollama) + ChromaDB |
| Answer generation | qwen3:8b (Ollama) |
| Text to speech | Piper, Italian voice it_IT-paola-medium |
| Interface | Gradio |

## Results

On 10 test questions with known answer pages, retrieval found the correct page among the top results **10/10** times (`python valuta.py`).

## Requirements

- Python 3.11
- [Ollama](https://ollama.com) with `bge-m3` and `qwen3:8b`
- Optional: NVIDIA GPU (tested on an RTX 3070 8 GB); falls back to CPU automatically

## Quick start (Windows)

```bash
py -3.11 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m pip install nvidia-cublas-cu12 "nvidia-cudnn-cu12==9.*"   # optional, GPU for Whisper
ollama pull bge-m3
ollama pull qwen3:8b
python scarica_dati.py   # downloads the sample manual + Italian Piper voice
python ingest.py         # indexes the PDFs in manuali/
python valuta.py         # retrieval test: is the right page found?
python rag.py "Come resetto l'allarme OIL?"
python app.py            # UI at http://127.0.0.1:7860
```

## Project structure

| File | Purpose |
|---|---|
| `config.py` | Shared settings (models, chunk size, paths) |
| `scarica_dati.py` | Downloads the sample manual and the Piper voice |
| `ingest.py` | PDF, then text chunks, then bge-m3 embeddings, then ChromaDB |
| `rag.py` | Retrieves relevant chunks and asks qwen3 for a grounded answer |
| `voice.py` | Speech to text (faster-whisper) and text to speech (Piper) |
| `app.py` | Gradio web interface |
| `valuta.py` + `domande_test.json` | Retrieval evaluation on 10 test questions |

## Sample manual

The public manual of the VAQUA Chef's Home vacuum packaging machine (Italian) is downloaded from the manufacturer's website and is not redistributed in this repository.

## Why

I work in technical after-sales support for packaging machinery. Technicians in the field need fast, hands-free answers from long manuals: this project is a local, private prototype of that idea.
