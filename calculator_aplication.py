import gradio as gr

def func_sum(num1, num2):
    return num1 + num2

print(func_sum(2, 3))

# Creating interface
iface = gr.Interface(
    fn=func_sum, #funcition 
    inputs=["number", "number"],
    outputs="number",
    title = "Sum Calculator",
    description="Enter two numbers to get the sum.",
    theme="default"
)

iface.launch()
