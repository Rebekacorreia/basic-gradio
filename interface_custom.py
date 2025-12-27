import gradio as gr

def custom_text(text, background_color, text_color, font_size, font_family):
    text_style = (
        f"color: {text_color};"
        f"background-color: {background_color};"
        f"font-size: {font_size}px;"
        f"font-family: {font_family};"
    )
    return f'<div style="{text_style}">{text}</div>'

iface = gr.Interface(
    fn=custom_text,
    inputs=[
        gr.Textbox(label="Text", placeholder="Enter your text here"),
        gr.ColorPicker(label="Background Color"),
        gr.ColorPicker(label="Text Color"),
        gr.Slider(minimum=10, maximum=100, label="Font Size", value=20),
        gr.Radio(
            choices=["Arial", "Courier New", "Georgia", "Times New Roman", "Verdana"],
            label="Font Family"
        )
    ],
    outputs=gr.HTML(label="Text Customizer"),
    title="Customized Text",
    description="Customize the text color, background color, font size, and font style."
)

iface.launch()