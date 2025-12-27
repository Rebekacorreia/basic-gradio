import gradio as gr

def temperature_converter(temperature, scale):
    if scale == "Celsius":
        return (temperature * 9/5) + 32
    else:
        return (temperature - 32) * 5/9
    
iface = gr.Interface(
    fn=temperature_converter,
    inputs=[
        gr.Number(label="Temperature", precision=2),
        gr.Radio(
            choices=["Celsius", "Fahrenheit"],
            label="Convert from"
        )
    ],
    outputs=gr.Number(label="Result"),
    title="Temperature Converter",
    description="Convert temperatures between Celsius and Fahrenheit."
)

iface.launch()