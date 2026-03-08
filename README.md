# AI Resume Analyzer

A simple, fast, and intelligent web application built with Python and Streamlit that uses AI to analyze resumes in PDF format. Upload your resume and get an instant score, strengths, missing skills, actionable suggestions, and recommended job roles!

## Features

- **PDF Extraction:** Seamlessly extracts text from uploaded PDF resumes.
- **AI-Powered Analysis:** Leverages Groq's blazing fast `llama-3.1-8b-instant` model for high-quality resume evaluations.
- **Comprehensive Feedback:**
  - 💯 Resume Score (out of 100)
  - 💪 Key Strengths
  - ⚠️ Missing Skills
  - 💡 Actionable Suggestions for Improvement
  - 🎯 Recommended Job Roles
- **Clean UI:** Built with Streamlit for a responsive and intuitive user experience.

## Prerequisites

Before running the application, ensure you have the following installed:
- Python 3.8+
- A [Groq API Key](https://console.groq.com/keys) (Note: The app is currently pre-configured with a specific key).

## Installation

1. Clone or download this repository.
2. Open your terminal and navigate to the project directory:
   ```bash
   cd "path/to/ai resume analy"
   ```
3. (Optional but recommended) Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```
4. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Start the Streamlit application:
   ```bash
   streamlit run app.py
   ```
2. The app will automatically open in your default web browser (usually at `http://localhost:8501`).
3. Your Groq API key is pre-filled in the sidebar.
4. Upload your resume (in `.pdf` format) using the main file uploader.
5. Click the **"🔍 Analyze Resume"** button and wait a few seconds for your comprehensive AI analysis!

## Technologies Used

- **[Streamlit](https://streamlit.io/):** For the web application framework.
- **[PyPDF2](https://pypdf2.readthedocs.io/):** For extracting text from PDF files.
- **[Groq API](https://groq.com/):** For rapid and intelligent AI inference.
