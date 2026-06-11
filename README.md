\# AI Class Notes Tutor



An AI-powered study assistant built with Python, Streamlit, Ollama, and retrieval-based workflows.



\## Features



\* Upload class notes as PDF files

\* Ask questions based on uploaded notes

\* Retrieves relevant sections from the notes

\* Answers using a local AI model through Ollama

\* Provides simple explanations, key terms, examples, and practice questions



\## Tools Used



\* Python

\* Streamlit

\* Ollama

\* llama3.2

\* pypdf

\* scikit-learn



\## How to Run



1\. Install dependencies:



```bash

py -m pip install streamlit pypdf ollama scikit-learn

```



2\. Download the Ollama model:



```bash

ollama pull llama3.2

```



3\. Run the app:



```bash

py -m streamlit run app.py

```



\## Project Purpose



This project demonstrates a local RAG-style AI application that reads uploaded course materials, retrieves relevant information, and generates helpful study responses without using an external API.



