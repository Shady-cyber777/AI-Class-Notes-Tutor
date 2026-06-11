import streamlit as st
import pypdf
import ollama
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="AI Class Notes Tutor", layout="centered")

st.title("AI Class Notes Tutor")
st.write("Upload class notes PDF files and ask questions based on your notes.")

uploaded_files = st.file_uploader(
    "Upload class notes PDF files",
    type=["pdf"],
    accept_multiple_files=True
)

question = st.text_input("Ask a question about your notes")

def extract_text_from_pdf(file):
    reader = pypdf.PdfReader(file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text

def split_text(text, chunk_size=700):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)

    return chunks

def find_relevant_chunks(chunks, question, top_k=4):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(chunks + [question])

    question_vector = vectors[-1]
    chunk_vectors = vectors[:-1]

    similarities = cosine_similarity(question_vector, chunk_vectors).flatten()
    top_indexes = similarities.argsort()[-top_k:][::-1]

    return [chunks[i] for i in top_indexes]

if st.button("Ask Tutor"):
    if not uploaded_files:
        st.error("Please upload at least one PDF file.")
    elif question.strip() == "":
        st.error("Please type a question.")
    else:
        with st.spinner("Reading your notes and generating an answer..."):

            all_text = ""

            for file in uploaded_files:
                all_text += extract_text_from_pdf(file) + "\n"

            chunks = split_text(all_text)

            if len(chunks) == 0:
                st.error("No readable text was found in the uploaded PDF.")
            else:
                relevant_chunks = find_relevant_chunks(chunks, question)
                context = "\n\n".join(relevant_chunks)

                prompt = f"""
You are an AI class notes tutor.

Answer the student's question using only the class notes below.

If the answer is not in the notes, say:
"I could not find that in the uploaded notes."

Class Notes:
{context}

Student Question:
{question}

Give:
1. Simple answer
2. Short explanation
3. Key terms
4. Example if possible
5. Practice question
"""

                response = ollama.chat(
                    model="llama3.2",
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )

                st.subheader("Tutor Answer")
                st.write(response["message"]["content"])