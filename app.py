"""Interfaccia Gradio: domanda a voce o scritta -> risposta letta + fonti."""
import gradio as gr

import rag
import voice


def chiedi(audio, testo):
    domanda = (testo or "").strip()
    if not domanda and audio:
        domanda = voice.transcribe(audio)
    if not domanda:
        return "", "Fai una domanda a voce o scrivila.", None, ""
    risposta, hits = rag.answer(domanda)
    fonti = "\n".join(f"- {h['file']}, pagina PDF {h['pagina_pdf']} (distanza {h['distanza']})" for h in hits)
    return domanda, risposta, voice.speak(risposta), fonti


with gr.Blocks(title="Assistente vocale per manuali tecnici") as demo:
    gr.Markdown("## Assistente vocale per manuali tecnici\nTutto in locale: faster-whisper, bge-m3 + ChromaDB, qwen3, Piper.")
    with gr.Row():
        mic = gr.Audio(sources=["microphone"], type="filepath", label="Domanda a voce")
        txt = gr.Textbox(label="...oppure scrivila", placeholder="Come resetto l'allarme OIL?")
    btn = gr.Button("Chiedi", variant="primary")
    domanda = gr.Textbox(label="Domanda capita")
    risposta = gr.Textbox(label="Risposta", lines=5)
    audio_out = gr.Audio(label="Risposta letta", autoplay=True)
    fonti = gr.Markdown()
    btn.click(chiedi, [mic, txt], [domanda, risposta, audio_out, fonti])

if __name__ == "__main__":
    demo.launch()
