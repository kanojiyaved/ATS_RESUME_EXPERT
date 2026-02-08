# ======================= FINAL WORKING SINGLE-CELL CODE =======================

from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import google.generativeai as genai

# ---- PDF reader fallback ----
try:
    from pypdf import PdfReader
except ModuleNotFoundError:
    from PyPDF2 import PdfReader

# ---------------- CONFIG ----------------
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# ---------------- GEMINI FUNCTION ----------------
def get_gemini_response(system_prompt, resume_text, job_description):
    # Use the correct model name (available in current API)
    model_name = "gemini-2.5-flash"
    
    st.write(f"Using model: {model_name}")
    
    try:
        # Use the GenerativeModel class
        model = genai.GenerativeModel(model_name)
        response = model.generate_content(
            contents=f"""
{system_prompt}

===== RESUME =====
{resume_text}

===== JOB DESCRIPTION =====
{job_description}
"""
        )
        return response.text
    except Exception as e:
        st.error(f"Error generating response: {e}")
        return None

# ---------------- PDF TEXT EXTRACTION ----------------
def extract_resume_text(uploaded_file):
    reader = PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted
    return text

# ---------------- STREAMLIT UI ----------------
st.set_page_config(page_title="ATS Resume Expert")
st.header("📄 ATS Resume Tracking System")

job_description = st.text_area("Job Description")
uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

if uploaded_file:
    st.success("Resume uploaded successfully")

submit1 = st.button("Tell Me About My Resume")
submit3 = st.button("Percentage Match")

# ---------------- PROMPTS ----------------
input_prompt1 = """
You are an experienced Technical HR Manager.
Review the resume against the job description.
Explain strengths, weaknesses, and role alignment.
"""

input_prompt3 = """
You are a professional ATS scanner.
Evaluate the resume against the job description.
Return:
1) Percentage match
2) Missing keywords
3) Final thoughts
"""

# ---------------- ACTIONS ----------------
if submit1:
    if not uploaded_file:
        st.warning("Please upload a resume PDF.")
    else:
        resume_text = extract_resume_text(uploaded_file)
        response = get_gemini_response(input_prompt1, resume_text, job_description)
        st.subheader("📌 Resume Review")
        st.write(response)

elif submit3:
    if not uploaded_file:
        st.warning("Please upload a resume PDF.")
    else:
        resume_text = extract_resume_text(uploaded_file)
        response = get_gemini_response(input_prompt3, resume_text, job_description)
        st.subheader("📊 ATS Match Result")
        st.write(response)

# ======================= END =======================
