import PyPDF2
import streamlit as st
from sentence_transformers import SentenceTransformer, util

# -------------------------------
# Page setup
# -------------------------------
st.set_page_config(page_title="AI Resume Analyzer", page_icon="🧠")
st.title("🧠 AI Resume Analyzer")
st.write("Upload your CV and paste a job description to see how well they match!")

# -------------------------------
# Load the SentenceTransformer model
# -------------------------------
@st.cache_resource
def load_model():
    return SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

model = load_model()

# -------------------------------
# Upload CV (PDF)
# -------------------------------
uploaded_file = st.file_uploader("📄 Upload your CV (PDF)", type=["pdf"])

cv_text = ""
if uploaded_file is not None:
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    for page in pdf_reader.pages:
        text = page.extract_text()
        if text:
            cv_text += text + "\n"

# -------------------------------
# Job description input
# -------------------------------
job_desc = st.text_area("💼 Paste the job description here", height=200)

# -------------------------------
# Analyze similarity
# -------------------------------
if st.button("🚀 Analyze Match"):
    if cv_text.strip() == "" or job_desc.strip() == "":
        st.warning("Please upload a CV and provide a job description.")
    else:
        # Convert text to embeddings
        cv_embedding = model.encode(cv_text, convert_to_tensor=True)
        job_embedding = model.encode(job_desc, convert_to_tensor=True)

        # Compute cosine similarity
        similarity = util.cos_sim(cv_embedding, job_embedding).item()
        score = round(similarity * 100, 2)

        # Display result
        st.subheader("📊 Analysis Result")
        st.metric(label="AI Resume Fit", value=f"{score} %")

        # Simple feedback
        if score >= 80:
            st.success("💪 Excellent match! Your CV is highly relevant to this role.")
        elif score >= 60:
            st.info("🙂 Good match — consider adding a few more role-specific keywords.")
        else:
            st.warning("⚠️ Low match. You may want to tailor your CV for this position.")
