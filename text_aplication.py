import gradio as gr

def reverse_txt(text):
    reverse_text = text[::-1]
    return reverse_text, len(reverse_text)

#print(reverse_txt("Lorem ipsum dolor sit amet."))

# Creating interface
iface = gr.Interface(
    fn=reverse_txt,
    inputs="text",
    outputs=["text", "number"],
    title="Text Reverser",
    description="Write a text below and reverse it."
)

iface.launch()