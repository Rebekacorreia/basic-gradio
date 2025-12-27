import gradio as gr
import string
from collections import Counter

def text_analyze(text):
    clear_text = text.translate(str.maketrans("","",string.punctuation))
    word = clear_text.split()

    num_word = len(word)
    num_characters = len(text)

    frequency = Counter(word)
    frequency_html = "<br>".join(
        [f"{word}: {counting}" for word, counting in frequency.items()]
    )

    return num_word, num_characters, frequency_html

iface = gr.Interface(
    fn= text_analyze,
    inputs=[
        gr.Textbox(label="Text", placeholder="Type text here", lines=6)
    ],
    outputs=[
        gr.Number(label="Number of words"),
        gr.Number(label="Number of characters"),
        gr.HTML(label="Words frequency")       
    ],
    title="Text Analyzer",
    description="Enter a text to analyze word count, character count, and word frequency"
)

iface.launch()