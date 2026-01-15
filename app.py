import streamlit as st
from PyPDF2 import PdfReader
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# -----------------------------
# BASIC UI STYLING
# -----------------------------
st.markdown("""
<style>
.big { font-size:20px; font-weight:600; }
.card {
    padding:15px;
    border-radius:10px;
    background-color:#f5f7fa;
    margin-bottom:10px;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# SKILL DATABASE
# -----------------------------
SKILLS_DB = [
    "python", "java", "c", "c++", "sql", "excel",
    "machine learning", "deep learning", "ai",
    "data analysis", "power bi", "tableau",
    "html", "css", "javascript", "react", "flutter"
]

# -----------------------------
# PDF TEXT EXTRACTION
# -----------------------------
def extract_text_from_pdf(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text.lower()

# -----------------------------
# SKILL EXTRACTION
# -----------------------------
def extract_skills(text):
    return [
        skill for skill in SKILLS_DB
        if re.search(r"\b" + re.escape(skill) + r"\b", text)
    ]

# -----------------------------
# ATS SCORE
# -----------------------------
def ats_score(text):
    score = 0
    if "skill" in text: score += 25
    if "experience" in text or "internship" in text: score += 25
    if "education" in text or "degree" in text: score += 20
    if len(text.split()) > 300: score += 15

    keywords = ["python", "sql", "project", "ai", "ml", "data"]
    score += min(sum(1 for k in keywords if k in text) * 3, 15)

    return min(score, 100)

# -----------------------------
# JD MATCHING
# -----------------------------
def jd_resume_match(resume_text, jd_text):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([resume_text, jd_text])
    return round(cosine_similarity(vectors[0], vectors[1])[0][0] * 100, 2)

# -----------------------------
# SKILL GAP
# -----------------------------
def skill_gap_explanation(found, required):
    missing = list(set(required) - set(found))
    if not missing:
        return "Strong skill match for this role."
    return "Missing key skills:\n" + "\n".join([f"- {s}" for s in missing])

def smart_suggestions(role, ats, match):
    tips = []
    if ats < 60:
        tips.append("Improve ATS by adding clear headings (Skills, Experience, Education).")
    if match < 70:
        tips.append("Add JD keywords naturally in resume content.")
    if role == "Software Developer":
        tips.append("Mention projects with APIs, DSA, and frameworks.")
    elif role == "Data Analyst":
        tips.append("Add dashboards, Power BI/Tableau projects with outcomes.")
    elif role == "AI Engineer":
        tips.append("Include ML models, datasets, and accuracy metrics.")
    tips.append("Add measurable achievements (numbers, %).")
    return tips

# -----------------------------
# FINAL SCORE
# -----------------------------
def final_score(ats, jd_match):
    return round((0.6 * ats) + (0.4 * jd_match), 2)

# -----------------------------
# PAGE SETUP
# -----------------------------
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")
st.title("📄 AI Resume Analyzer (Top MNC ATS Simulation)")

# -----------------------------
# FORM (SUBMIT BUTTON)
# -----------------------------
with st.form("resume_form"):
    uploaded_files = st.file_uploader(
        "Upload Resume(s) – PDF",
        type=["pdf"],
        accept_multiple_files=True
    )

    job_role = st.selectbox(
        "Select Job Role",
        ["Software Developer", "Data Analyst", "AI Engineer"]
    )

    ROLE_SKILLS = {
        "Software Developer": ["python", "java", "sql", "html", "css", "javascript"],
        "Data Analyst": ["python", "sql", "excel", "data analysis", "power bi"],
        "AI Engineer": ["python", "machine learning", "deep learning", "ai"]
    }

    jd_text = st.text_area("Paste Job Description (JD)", height=180)

    submitted = st.form_submit_button("🚀 Analyze Resumes")

# -----------------------------
# PROCESSING (ONLY AFTER SUBMIT)
# -----------------------------
if submitted:
    if not uploaded_files or not jd_text.strip():
        st.warning("Please upload at least one resume and paste the Job Description.")
    else:
        ranked = []

        for file in uploaded_files:
            text = extract_text_from_pdf(file)
            found = extract_skills(text)
            required = ROLE_SKILLS[job_role]

            ats = ats_score(text)
            match = jd_resume_match(text, jd_text.lower())
            final = final_score(ats, match)

            ranked.append({
                "name": file.name,
                "ats": ats,
                "match": match,
                "final": final,
                "found": found,
                "required": required
            })

        ranked.sort(key=lambda x: x["final"], reverse=True)

        st.subheader("🏆 Resume Ranking (HR Shortlist View)")

        for i, r in enumerate(ranked, 1):
            st.markdown(f"""
            <div class="card">
                <span class="big">{i}. {r['name']}</span><br>
                🧠 ATS Score: <b>{r['ats']}</b><br>
                🎯 JD Match: <b>{r['match']}%</b><br>
                ⭐ Final Score: <b>{r['final']}</b>
            </div>
            """, unsafe_allow_html=True)

            st.progress(r["final"] / 100)

            st.info(skill_gap_explanation(r["found"], r["required"]))

            for tip in smart_suggestions(job_role, r["ats"], r["match"]):
                st.write("•", tip)

            st.markdown("---")
