"""Piccolo test di qualità: la ricerca trova la pagina giusta? (vedi domande_test.json)"""
import json

import rag

test = json.load(open("domande_test.json", encoding="utf-8"))
ok = 0
for t in test:
    pagine = [h["pagina_pdf"] for h in rag.search(t["domanda"])]
    trovata = any(abs(p - t["pagina_pdf"]) <= 1 for p in pagine)  # tolleranza di una pagina
    ok += trovata
    print(f"{'OK ' if trovata else 'NO '} {t['domanda']}  -> pagine {pagine}, attesa {t['pagina_pdf']}")
print(f"\nPagina giusta tra i primi risultati: {ok}/{len(test)}")
