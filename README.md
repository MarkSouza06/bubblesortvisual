Bubble Sort Visualizer



Demo:
![alt text](image-4.png)
![alt text](ss1-1.png)


This app allows users to see how Bubble Sort works by sorting a list of numbers. Users can enter their own numbers or not type anything and let the app generate a random list. The sorted array is shown visually as a bar chart and also as text, so you can easily understand the result.



Problem Decomposition \& Computational Thinking



Decomposition: The Bubble Sort algorithm makes repeated passes through the array, exchanging each pair of elements if they are in the wrong order. After each complete pass, the largest unsorted element is in its proper position. This continues until no swaps are made during a pass, at which time the list is sorted.



Pattern Recognition: In every single pass, it finds a pattern when the largest remaining unsorted element "bubbles" to the top (the end of the array). The actions of comparing and swapping are repeated in a well-defined loop until the array is fully sorted.



Abstraction: The app abstracts away the internal comparisons and intermediate swaps for clarity and ease of use. Users get to see the final sorted array both visually as a bar chart and as a text list. Only the important input/outputs are exposed, which makes the process that's happening pretty understandable.



Algorithm Design:



User inputs a list of integers separated by commas or spaces, or leaves it empty to generate a random array.



The application checks the input to see if all of it is integers.



The Bubble Sort algorithm performs an internal sorting of the array.



The sorted array is then visualized as a Plotly bar chart and shown numerically on a text box.



Gradio uses a very simple interactive user interface that any user can operate easily without prior programming.



Steps to Run Locally

Make sure Python is installed.

Install dependencies with:

pip install -r requirements.txt
Run the app:
python app.py
Open the URL displayed in your terminal (usually http://127.0.0.1:7860).

Enter a list of numbers or leave empty to generate a random array, then click Sort to see the result.

Hugging Face Link

Currently, the Hugging Face Space deployment may not be functional. The app works fully locally, and screenshots above demonstrate its functionality.

Mark De Souza