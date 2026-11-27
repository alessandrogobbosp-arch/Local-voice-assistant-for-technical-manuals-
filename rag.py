"""Ricerca nei manuali + risposta con il modello locale.

Uso veloce da terminale: python rag.py "come resetto l'allarme OIL?"
"""
import sys

import chromadb
import ollama

import config

SYSTEM = (
    "Sei un assistente tecnico del post-vendita. Rispondi in italiano, in modo breve e pratico, "
    "usando SOLO le informazioni dei brani del manuale qui sotto. Se la risposta non c'è, "
    "dillo chiaramente. Non usare elenchi puntati o simboli: la risposta verrà letta ad alta voce."
)

_col = None


def collection():
    global _col
    if _col is None:
        client = chromadb.PersistentClient(path=str(config.DB_DIR))
        _col = client.get_collection(config.COLLECTION)
    return _col


def search(question: str, k: int = config.TOP_K) -> list[dict]:
    q_emb = ollama.embed(model=config.EMBED_MODEL, input=[question])["embeddings"]
    res = collection().query(query_embeddings=q_emb, n_results=k)
    return [
        {"testo": d, **m, "distanza": round(dist, 3)}
        for d, m, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0])
    ]


def answer(question: str) -> tuple[str, list[dict]]:
    hits = search(question)
    context = "\n\n".join(f"[{h['file']}, pagina PDF {h['pagina_pdf']}]\n{h['testo']}" for h in hits)
    resp = ollama.chat(
        model=config.LLM_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": f"Brani del manuale:\n{context}\n\nDomanda: {question}"},
        ],
        think=False,               # niente "ragionamento" visibile, risposta diretta
        options={"num_ctx": 8192, "temperature": 0.2},
    )
    return resp["message"]["content"].strip(), hits


if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) or "Cosa significa l'allarme OIL?"
    text, hits = answer(q)
    print(text)
    print("\nFonti:", ", ".join(f"{h['file']} p.{h['pagina_pdf']}" for h in hits))
