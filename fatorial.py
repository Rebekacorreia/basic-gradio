import gradio as gr
import math

def factorial(num):
    if num < 0:
        return "Please use a positive number"
    return math.factorial(num)

iface = gr.Interface(
    fn=factorial,
    inputs="number",
    outputs="number",
    title="Factorial",
    description="Write a text below to factorial."
)

iface.launch()