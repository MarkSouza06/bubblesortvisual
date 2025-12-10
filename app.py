import gradio as gr
import random
import plotly.graph_objects as go

def generate_array(size):
    return [random.randint(10, 100) for _ in range(size)]

def bubble_sort(arr):
    a = arr.copy()
    for i in range(len(a)):
        swapped = False
        for j in range(len(a) - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a

def visualize_sort(user_input, size):
    
    if user_input.strip():#parsing input or generating a random array
        try:
            arr = [int(x) for x in user_input.replace(",", " ").split()]
        except:
            return go.Figure(), "Please enter valid integers."
    else:
        arr = generate_array(size)

    sorted_arr = bubble_sort(arr)

    fig = go.Figure([go.Bar(y=sorted_arr, marker_color='blue')])#create bar chart of sorted array
    fig.update_layout(title="Bubble Sort", xaxis_title="Index", yaxis_title="Value")
    return fig, f"Sorted array: {sorted_arr}"#return figure and sorted array as text

with gr.Blocks() as demo:
    gr.Markdown("# Bubble Sort Visualizer")

    with gr.Row():
        user_input = gr.Textbox(label="Numbers", placeholder="e.g., 5,3,1,8", elem_id="input_box")
        size = gr.Slider(5, 25, value=10, step=1, label="Random Size", elem_id="slider_box")

    output_plot = gr.Plot()
    output_text = gr.Textbox(lines=2, elem_id="text_box")

    start_btn = gr.Button("Sort", elem_id="sort_btn")
    start_btn.click(visualize_sort, inputs=[user_input, size], outputs=[output_plot, output_text])

demo.launch(css="""
    #input_box, #slider_box, #text_box {background-color: #a020f0; color: white;}
    #sort_btn {background-color: #8000ff; color: white; font-weight: bold;}
""")
