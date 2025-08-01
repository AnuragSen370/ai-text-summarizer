import os
import PyPDF2
import streamlit as st
from typing import Union
from openai import OpenAI
from dotenv import load_dotenv
from langdetect import detect
import spacy

# Load environment variables
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Function to extract keywords
def extract_keywords(text: str) -> list:
    doc = nlp(text)
    return list(set([token.text for token in doc if token.is_alpha and not token.is_stop]))

# Function to read PDF
def read_pdf(file) -> str:
    reader = PyPDF2.PdfReader(file)
    return "".join(page.extract_text() for page in reader.pages)

# Summarize text using OpenAI
def summarize_text(text: str, max_points: int = 3, style: str = "bullet", language: str = "en") -> str:
    if not text.strip():
        return "⚠️ No content to summarize."
    
    styles = {
        "bullet": "in bullet points",
        "executive": "as an executive summary",
        "kids": "in simplified terms for kids"
    }

    prompt = f"Summarize this text {styles.get(style, 'in bullet points')} (max {max_points} points) in {language}:\n\n{text}"
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"❌ API Error: {str(e)}"
