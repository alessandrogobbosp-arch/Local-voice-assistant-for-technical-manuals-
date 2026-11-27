"""PDF -> pezzi di testo -> embedding bge-m3 -> ChromaDB.

Uso: python ingest.py   (rilegge tutti i PDF in manuali/)
"""
import chromadb
import ollama
from pypdf import PdfReader

import config


def split_text(text: str, size: int, overlap: int) -> list[str]:
    text = " ".join(text.split())
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return [c for c in chunks if len(c.strip()) > 40]


def embed(texts: list[str]) -> list[list[float]]:
    return ollama.embed(model=config.EMBED_MODEL, input=texts)["embeddings"]


def main() -> None:
    client = chromadb.PersistentClient(path=str(config.DB_DIR))
    try:
        client.delete_collection(config.COLLECTION)
    except Exception:
        pass
    col = client.create_collection(config.COLLECTION, metadata={"hnsw:space": "cosine"})

    for pdf in sorted(config.MANUALI_DIR.glob("*.pdf")):
        reader = PdfReader(pdf)
        docs, metas, ids = [], [], []
        for page_num, page in enumerate(reader.pages, start=1):
            for i, chunk in enumerate(split_text(page.extract_text() or "",
                                                 config.CHUNK_SIZE, config.CHUNK_OVERLAP)):
                docs.append(chunk)
                metas.append({"file": pdf.name, "pagina_pdf": page_num})
                ids.append(f"{pdf.stem}-p{page_num}-{i}")
        if docs:
            col.add(ids=ids, documents=docs, metadatas=metas, embeddings=embed(docs))
        print(f"{pdf.name}: {len(reader.pages)} pagine, {len(docs)} pezzi indicizzati")


if __name__ == "__main__":
    main()
