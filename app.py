import gradio as gr
from answer import answer_question


def chat(message, history):
    answer, chunks = answer_question(message, history)

    sources = sorted(set(chunk.metadata["source"] for chunk in chunks))
    sources_note = "\n\n---\n**Sources used:**\n" + "\n".join(f"- {s}" for s in sources)

    return answer + sources_note


demo = gr.ChatInterface(
    fn=chat,
    title="Rishabh's Personal Knowledge Assistant",
    description="Ask questions about Rishabh's background, skills and AI projects.",
)

if __name__ == "__main__":
    demo.launch()
