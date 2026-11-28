# Mini Cognitive Project

## Project Overview
This project implements a basic AI chatbot using the pre-trained Falcon-RW-1B language model from Hugging Face.

The chatbot accepts user questions, processes them using a tokenizer, and generates text responses using autoregressive language generation.

## Model Used
- Model: Falcon-RW-1B
- Framework: Hugging Face Transformers
- Deep Learning Framework: PyTorch

## Technologies Used
- Python
- PyTorch
- Transformers
- Accelerate

## Project Workflow
1. Install the required libraries.
2. Load the pre-trained Falcon-RW-1B model.
3. Load the corresponding tokenizer.
4. Select CPU or GPU for computation.
5. Tokenize the user input.
6. Generate a response using the language model.
7. Decode and display the generated response.

## Project Files
- `chatbot.ipynb` – Complete implementation.
- `requirements.txt` – Required dependencies.
- `outputs/` – Chatbot execution results.

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Jupyter Notebook:

```bash
jupyter notebook chatbot.ipynb
```

## Objective
To understand the basic implementation of a pretrained Large Language Model and its text generation process.

## Future Improvements
- Implement conversational memory.
- Improve response quality.
- Add an interactive chatbot interface.
- Experiment with different text generation parameters.
