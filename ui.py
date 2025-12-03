import gradio as gr
from backend import chat_with_bot, clear_history

def launch_ui():
    with gr.Blocks() as demo:

        # CSS Styling
        gr.HTML("""
        <style>
        .main-title {
            font-size: 28px;
            font-weight: 700;
            text-align: center;
            margin-bottom: 4px;
            font-family: 'Segoe UI', sans-serif;
            color: #2A4D69;
        }
        .chat-box textarea {
            height: 110px !important;
            border-radius: 10px !important;
            font-size: 15px;
            border: 2px solid #C0D6DF !important;
            background-color: #F2F7FA !important;
        }
        .response-box textarea {
            height: 160px !important;
            border-radius: 10px !important;
            font-size: 15px;
            border: 2px solid #C0D6DF !important;
            background-color: #F9FCFE !important;
        }
        .submit-btn, .clear-btn {
            font-size: 15px !important;
            font-weight: 600 !important;
            padding: 6px 0 !important;
            border-radius: 8px !important;
            width: 100%;
            color: white !important;
        }
        .submit-btn {
            background-color: #3E92CC !important;
        }
        .clear-btn {
            background-color: #E27D60 !important;
        }
        </style>
        """)

        gr.Markdown("<div class='main-title'>🕰️ HistoryBot</div>")

        with gr.Column():
            user_in = gr.Textbox(
                label="Ask a Question",
                placeholder="Who was Cleopatra?",
                elem_classes=["chat-box"]
            )

            output = gr.Textbox(
                label="Response",
                elem_classes=["response-box"]
            )

        with gr.Row():
            submit_btn = gr.Button("🚀 Ask", elem_classes="submit-btn")
            clear_btn = gr.Button("🗑️ Clear", elem_classes="clear-btn")

        # Connect Backend Functions
        submit_btn.click(fn=chat_with_bot, inputs=user_in, outputs=output)
        clear_btn.click(fn=clear_history, outputs=output)

    demo.launch()

if __name__ == "__main__":
    launch_ui()
