# AI Resume Analyzer with ATS & JD Matching

An **AI-powered resume screening system** that simulates **enterprise Applicant Tracking Systems (ATS)** and performs **Job Description–Resume matching** using **applied NLP techniques**.

This project focuses on **explainable AI** and transparent scoring, making it suitable for real-world HR decision support and academic evaluation.

---

## 🚀 Features
- 📄 Upload and analyze multiple resumes (PDF)
- 🧠 ATS compatibility scoring (rule-based, explainable)
- 🎯 Job Description–Resume semantic matching using NLP
- ⭐ Weighted final resume score for fair ranking
- 📊 Skill-gap analysis with actionable improvement suggestions
- 🖥️ Interactive HR-ready dashboard built with Streamlit

---

## 🧠 Technical Approach
- **Text Extraction:** PDF parsing using PyPDF2  
- **NLP Matching:** TF-IDF Vectorization + Cosine Similarity  
- **ATS Simulation:** Rule-based scoring on structure & keywords  
- **Decision Logic:** Weighted scoring (ATS + JD Match)

---

## 🛠️ Tech Stack
- Python
- Streamlit
- Scikit-learn
- NLP (TF-IDF, Cosine Similarity)
- PDF Parsing

---

## ▶️ How to Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
