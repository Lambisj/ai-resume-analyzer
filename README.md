# 🧠 AI Resume Analyzer

An open-source **AI-powered resume analyzer** that compares your CV with a job description and gives you a similarity score — no paid APIs required!

---

## 🚀 Features
- 📄 Upload your CV (PDF format)
- 💼 Paste a job description
- 🤖 AI calculates semantic similarity (0–100%)
- 🧩 Feedback messages based on match score
- 🌐 Built with open-source NLP models (Hugging Face / SentenceTransformers)
- 🧠 Clean and interactive Streamlit interface

---

## 🧰 Tech Stack
- **Python 3.10+**
- **Streamlit**
- **SentenceTransformers**
- **PyPDF2**
- **scikit-learn**
- **Torch**

---

## ⚙️ Installation (Local Setup)

```bash
# 1️⃣ Clone the repository
git clone https://github.com/<your-username>/ai-resume-analyzer.git
cd ai-resume-analyzer

# 2️⃣ Create a virtual environment
python -m venv .venv
.\.venv\Scripts\activate

# 3️⃣ Install dependencies
pip install -r requirements.txt

# 4️⃣ Run the app
streamlit run app/app.py
