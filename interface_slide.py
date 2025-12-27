import gradio as gr
import numpy as np
from PIL import Image
import io
import base64

def creating_slide(title, text, imagem, backgroundcolor, fontcolor):
    fontstyle=(
        f"background-color: {backgroundcolor};"
        f"color: {fontcolor};"
        "padding: 20px;"
        "text-align: center;"
    )

    img_html = ""
    if imagem is not None:
        buffered = io.BytesIO()
        Image.fromarray(imagem).save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode()
        img_html = (
            f"<img src='data:image/png;base64,{img_str}'"
            "style='max-width: 100%; height: auto;'>"
        )
    
    slide_html = f""" 
        <div style="{fontstyle}">
            <h1>{title}</h1>
            <p>{text}</p>
            {img_html}
        </div>
    """
    return slide_html

iface = gr.Interface(
    fn=creating_slide,
    inputs=[
        gr.Textbox(label="Slide title", placeholder="Type the text here"),
        gr.Textbox(label="Slide Text", placeholder="Type the text here"),
        gr.Image(type="numpy", label="Slide image"),
        gr.ColorPicker(label="Background Color"),
        gr.ColorPicker(label="Font color")
    ],
    outputs=gr.HTML(label="Customized Slide"),
    title="Slide Creator",
    description="Personalized Slide"
)

iface.launch()