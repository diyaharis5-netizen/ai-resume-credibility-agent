import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq
from utils import extract_text_from_pdf
from prompts import RESUME_ANALYSIS_PROMPT

# Load environment variables
load_dotenv()

# Get Groq API key
api_key = os.getenv("GROQ_API_KEY")

# Initialize Groq client
client = Groq(api_key=api_key)

st.set_page_config(page_title="AI Resume Credibility Agent", page_icon="🤖")

st.title("AI Resume Credibility Agent 🤖")
st.write("Upload your resume and get AI credibility analysis!")

# Upload Resume
uploaded_resume = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

# Job Description Input
job_description = st.text_area("Paste Job Description (Optional)")

if st.button("Analyze Resume"):
    if uploaded_resume is not None:
        with st.spinner("Analyzing Resume with AI..."):
            try:
                # Extract text from PDF
                resume_text = extract_text_from_pdf(uploaded_resume)

                # Create prompt
                prompt = RESUME_ANALYSIS_PROMPT.format(
                    resume_text=resume_text,
                    job_description=job_description
                )

                # Groq API call (FREE LLM)
                response = client.chat.completions.create(
                    model="llama-3.1-8b-instant",  # Free & fast model
                    messages=[
                        {"role": "system", "content": "You are an expert HR AI assistant."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.3,
                    max_tokens=800,
                )

                result = response.choices[0].message.content

                # Display result
                st.subheader("📊 Analysis Result")
                st.write(result)

            except Exception as e:
                st.error(f"Error: {str(e)}")
    else:
        st.warning("Please upload a resume PDF first.")