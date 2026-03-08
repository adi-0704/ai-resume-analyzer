import streamlit as st
import PyPDF2
from groq import Groq
import json

def extract_text_from_pdf(uploaded_file):
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in pdf_reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"
    return text

def analyze_resume(text, api_key):
    client = Groq(api_key=api_key)
    
    prompt = f"""
    You are an expert AI Resume Analyzer. Please analyze the following resume text and provide the results in JSON format with the exact keys:
    - "score": A numeric score out of 100 based on standard industry expectations.
    - "strengths": A list of strings detailing key strengths identified in the resume.
    - "missing_skills": A list of strings detailing common skills or sections that are missing or could be improved.
    - "suggestions": A list of strings with actionable suggestions for improvement.
    - "recommended_roles": A list of strings suggesting suitable job roles based on the resume.

    Resume Text:
    {text}
    """
    
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a professional resume reviewer. Always respond with valid JSON matching the requested structure."},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"}
    )
    
    return json.loads(response.choices[0].message.content)

def main():
    st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")
    
    st.title("📄 AI Resume Analyzer")
    st.markdown("Upload your resume in PDF format to get an AI-powered analysis including a score, strengths, missing skills, and suggestions!")
    
    # Sidebar for API Key
    with st.sidebar:
        st.header("⚙️ Settings")
        api_key = st.text_input("Enter your Groq API Key", type="password", value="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", help="Get your API key from https://console.groq.com/keys")
        st.markdown("---")
        st.markdown("Built with Python, Streamlit, PyPDF2, and Groq.")
    
    uploaded_file = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])
    
    if uploaded_file is not None:
        st.success("File uploaded successfully! Click the button below to analyze.")
        
        if st.button("🔍 Analyze Resume", type="primary"):
            if not api_key:
                st.error("⚠️ Please enter your Groq API key in the sidebar to continue.")
                return
                
            with st.spinner("🤖 Analyzing resume... This may take a few moments."):
                try:
                    resume_text = extract_text_from_pdf(uploaded_file)
                    
                    if not resume_text.strip():
                        st.error("Could not extract text from the PDF. Please ensure it is a text-based PDF and not a scanned image.")
                        return
                    
                    analysis = analyze_resume(resume_text, api_key)
                    
                    st.markdown("---")
                    st.header("📊 Analysis Results")
                    
                    # Score Section
                    score = analysis.get("score", 0)
                    try:
                        score_val = int(score)
                    except (ValueError, TypeError):
                        score_val = 0
                        
                    st.metric(label="Resume Score", value=f"{score_val} / 100")
                    st.progress(max(0.0, min(1.0, score_val / 100.0)))
                    
                    st.markdown("---")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("💪 Key Strengths")
                        strengths = analysis.get("strengths", [])
                        if strengths:
                            for strength in strengths:
                                st.markdown(f"- ✅ {strength}")
                        else:
                            st.write("None found.")
                            
                        st.subheader("🎯 Recommended Roles")
                        roles = analysis.get("recommended_roles", [])
                        if roles:
                            for role in roles:
                                st.markdown(f"- 💼 {role}")
                        else:
                            st.write("None found.")
                            
                    with col2:
                        st.subheader("⚠️ Missing Skills")
                        missing = analysis.get("missing_skills", [])
                        if missing:
                            for skill in missing:
                                st.markdown(f"- ❌ {skill}")
                        else:
                            st.write("None found.")
                            
                        st.subheader("💡 Suggestions for Improvement")
                        suggestions = analysis.get("suggestions", [])
                        if suggestions:
                            for suggestion in suggestions:
                                st.markdown(f"- 📌 {suggestion}")
                        else:
                            st.write("None found.")
                            
                except Exception as e:
                    st.error(f"An error occurred during analysis: {str(e)}")

if __name__ == "__main__":
    main()
