# 🧠 AI Text Summarizer

A powerful, responsive web app that summarizes text, PDFs, or URLs using OpenAI’s GPT model. Built with Streamlit, Python, and natural language processing techniques.

---

## 🚀 Features

- 🔍 Summarize plain text, PDF documents, or website URLs
- 🧠 Uses OpenAI's API for accurate & context-aware summaries
- 🌐 Clean and modern UI with HTML/CSS styling
- 📌 Extracts keywords from the input content
- 🗣️ Supports multiple summary modes (brief, detailed, bullet points)
- 📄 PDF text extraction using `PyPDF2`

---

## 📸 Screenshots

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit, HTML, CSS
- **Backend:** Python, OpenAI API
- **Libraries:** 
  - `openai`
  - `streamlit`
  - `PyPDF2`
  - `requests`
  - `beautifulsoup4`
  - `dotenv`
  - `spacy` (for keyword extraction)

---

## 📁 Project Structure

AI-Text-Summarizer/
│
├── app.py # Streamlit frontend
├── text_summarizer.py # Core summarization logic
├── templates/
│ └── index.html # Custom HTML (optional if using Streamlit defaults)
├── .env # Stores OpenAI API key
├── .gitignore
├── requirements.txt

---

## ⚙️ Setup Instructions

1. **Clone the repo**
```bash
git clone https://github.com/AnuragSen370/ai-text-summarizer.git
cd ai-text-summarizer

python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt

Add your OpenAI API key
Create a .env file:
OPENAI_API_KEY=your_openai_key_here

streamlit run app.py

💡 Example Use Cases
Summarizing long articles into bullet points

Quickly understanding the gist of research papers

Creating TL;DRs for emails or documents

Extracting key points from web content

Made with ❤️ by Anurag Sen

📧 Email: anuragsen2018@gmail.com

🐙 GitHub: github.com/AnuragSen370




