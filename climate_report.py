import gradio as gr
import string
from collections import Counter

def temperature_converter(temperature, scale):
    if scale == "Celsius":
        return (temperature * 9/5) + 32
    else:
        return (temperature - 32) * 5/9
    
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

def create_report(temperature, scale, condition, text):
    temp_conversor = temperature_converter(temperature, scale)
    num_word, num_characters, frequency = text_analyze(text)

    report = (
        f"🌤️ Climate Report\n\n"
        f"**Temperature:** {temp_conversor:.2f}{'F' if scale=='Celsius' else 'C'}\n"
        f"**Climate Condition:**  {condition}\n"
        f"**Description:** {text}\n\n"
        f"-**Number of words: {num_word}\n\n"
        f"-**Number of characters: {num_characters}\n\n"
        f"-**Word Frequency: {frequency}\n"

    )

    return report

iface = gr.Interface(
    fn=create_report,
    inputs=[
        gr.Number(label="Temperature",precision=2),
        gr.Radio(choices = ["Celsius", "Fahrenheit"], label="Convert from"),
        gr.Dropdown(
            choices=["Sunny", "Raining", "Cold", "Hot"],
            label="Climate condition"
        ),
        gr.Textbox(label="Climate Description", lines=4, placeholder="Describe the weather")
    ],
    outputs=gr.Markdown(label="Climate Report"),
    title="Weather Report"
)

iface.launch()