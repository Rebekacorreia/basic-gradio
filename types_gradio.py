import gradio as gr

def data_processing(text, num, img, text_list, color, options):
    reversed_text = text[::-1]
    d_num = num * 2
    message_img = "Success! uploaded image" if img else "IMAGE UPLOAD FAILED!"

    process_list=[[items] for items in text_list.splitlines()] if text_list else []

    return(
        reversed_text,
        d_num,
        message_img,
        process_list,
        f"Selected color: {color}",
        options
    )

iface = gr.Interface(
    fn=data_processing,
    inputs=[
        gr.Textbox(label="Text", placeholder="Type text here..."),
        gr.Slider(minimum=0, maximum=100, label="Number", value=0),
        gr.Image(type="pil", label="Image"),
        gr.Textbox(label="Items list", lines=4, placeholder="Item1\nItem 2"),
        gr.ColorPicker(label="Select Color"),
        gr.CheckboxGroup(
            choices=["Option 1", "Option 2", "Option 3"],
            label="Choose the option bellow:")
    ],
    outputs=[
        gr.Textbox(label="Reversed text"),
        gr.Number(label="Multiplied number"),
        gr.Textbox(label="Image status"),
        gr.Dataframe(label= "List Items", headers=["Items"]),
        gr.Textbox(label="Selected color"),
        gr.Textbox(label="Selected option")
    ],
    title="Input and output - data types",
    description="Enter text, a number, an image, a list of items, a color and options"
)

iface.launch()