import streamlit as st
from text_summarizer import summarize_text, read_pdf, extract_keywords
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title="AI Text Summarizer", layout="centered")

# Custom CSS styling
st.markdown("""
    <style>
        .main {
            background-color: #f9f9f9;
        }
        .title {
            font-size: 2.5em;
            color: #4A90E2;
            font-weight: bold;
            text-align: center;
        }
        .subtext {
            color: #777;
            font-size: 1em;
            text-align: center;
            margin-bottom: 20px;
        }
        .stTextArea, .stFileUploader {
            background-color: #fff !important;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">🧠 AI Text Summarizer</div>', unsafe_allow_html=True)
st.markdown('<div class="subtext">Summarize large text blocks or PDFs using OpenAI</div>', unsafe_allow_html=True)

uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])
text_input = st.text_area("Or enter your text here", height=200)

if st.button("Summarize"):
    with st.spinner("Summarizing..."):
        if uploaded_file:
            text = read_pdf(uploaded_file)
        else:
            text = text_input

        if text:
            summary = summarize_text(text)
            keywords = extract_keywords(text)

            st.subheader("Summary")
            st.success(summary)

            st.subheader("Keywords")
            st.info(", ".join(keywords))
        else:
            st.warning("Please upload a PDF or enter text.")
