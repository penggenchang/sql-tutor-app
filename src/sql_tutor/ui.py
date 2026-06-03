from __future__ import annotations

import gradio as gr

from .presets import PRESET_QUESTIONS
from .tutor import SqlTutor


def fill_from_dropdown(choice: str):
    return gr.update(value=choice)


def build_ui(tutor: SqlTutor) -> gr.Blocks:
    with gr.Blocks() as demo:
        gr.Markdown(
            "# SQL Tutor (Powered by Phi-3 Mini)\n"
            "Learn SQL by asking questions or using examples."
        )

        with gr.Row():
            question_input = gr.Textbox(label="Ask your SQL question", lines=2)
            preset_dropdown = gr.Dropdown(
                choices=PRESET_QUESTIONS,
                label="Choose a sample question",
                interactive=True,
            )

        with gr.Row():
            submit_btn = gr.Button("Ask")
            export_btn = gr.Button("Download Q&A")

        chatbot = gr.Chatbot(label="Conversation History", type="messages")

        preset_dropdown.change(
            fn=fill_from_dropdown, inputs=preset_dropdown, outputs=question_input
        )
        submit_btn.click(
            fn=tutor.generate_response, inputs=[question_input, chatbot], outputs=[chatbot]
        )
        export_btn.click(fn=tutor.export_chat, outputs=gr.File())

    return demo
