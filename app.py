import streamlit as st
import pdfplumber
import pandas as pd
import plotly.express as px

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="SkillSync AI",
    page_icon="💼",
    layout="wide"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown(
    """
    <style>

    .stApp {
        background: linear-gradient(
            to right,
            #e3f2fd,
            #fce4ec
        );
    }

    .title {
        font-size: 50px;
        font-weight: bold;
        color: #0d47a1;
        text-align: center;
        margin-top: 10px;
    }

    .subtitle {
        text-align: center;
        color: #424242;
        font-size: 20px;
        margin-bottom: 30px;
    }

    .stTextArea textarea {
        background-color: white;
        border-radius: 12px;
        border: 2px solid #90caf9;
        color: black;
    }

    .stFileUploader {
        background-color: white;
        padding: 15px;
        border-radius: 12px;
    }

    .stButton>button {
        background: linear-gradient(
            to right,
            #1976d2,
            #7b1fa2
        );
        color: white;
        border-radius: 12px;
        height: 50px;
        width: 100%;
        font-size: 18px;
        border: none;
        font-weight: bold;
    }

    .stButton>button:hover {
        background: linear-gradient(
            to right,
            #1565c0,
            #6a1b9a
        );
        color: white;
    }

    [data-testid="metric-container"] {
        background-color: white;
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
    }

    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# HEADER
# -----------------------------
st.markdown(
    '<div class="title">SkillSync AI 💼</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Powered Resume Analyzer & Job Matcher</div>',
    unsafe_allow_html=True
)

# -----------------------------
# SKILLS DATABASE
# -----------------------------
skills_db = [
    "python",
    "java",
    "sql",
    "machine learning",
    "data analysis",
    "excel",
    "power bi",
    "tableau",
    "html",
    "css",
    "javascript",
    "react",
    "mongodb",
    "flask",
    "django",
    "data science",
    "numpy",
    "pandas",
    "deep learning",
    "nlp",
    "aws",
    "git",
    "github",
    "rest api",
    "oop",
    "dbms",
    "problem solving"
]

# -----------------------------
# PDF TEXT EXTRACTION
# -----------------------------
def extract_text_from_pdf(file):

    text = ""

    with pdfplumber.open(file) as pdf:

        for page in pdf.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted

    return text


# -----------------------------
# SKILL EXTRACTION
# -----------------------------
def extract_skills(text):

    found = []

    for skill in skills_db:

        if skill.lower() in text.lower():
            found.append(skill)

    return found


# -----------------------------
# EXPERIENCE CHECK
# -----------------------------
def check_experience(text):

    keywords = ["intern", "experience", "worked"]

    for word in keywords:

        if word in text.lower():
            return True

    return False


# -----------------------------
# EDUCATION CHECK
# -----------------------------
def check_education(text):

    education_keywords = [
        "b.tech",
        "bachelor",
        "engineering",
        "degree"
    ]

    for word in education_keywords:

        if word in text.lower():
            return True

    return False


# -----------------------------
# ATS SCORE
# -----------------------------
def calculate_ats(skill_score, resume_text, job_desc):

    project_score = 20 if "project" in resume_text.lower() else 10

    education_score = 20 if check_education(resume_text) else 0

    # Fresher-friendly logic
    if "0-2" in job_desc.lower():

        experience_score = 20

    else:

        experience_score = (
            20 if check_experience(resume_text) else 5
        )

    ats = (
        skill_score +
        project_score +
        education_score +
        experience_score
    )

    return min(ats, 100)


# -----------------------------
# SUGGESTIONS
# -----------------------------
def generate_suggestions(missing_skills, ats_score):

    suggestions = []

    for skill in missing_skills:

        suggestions.append(
            f"Improve knowledge in {skill} and build related projects."
        )

    if ats_score < 70:

        suggestions.append(
            "Add more real-world projects to strengthen your profile."
        )

    suggestions.append(
        "Add GitHub and deployed project links to your resume."
    )

    suggestions.append(
        "Practice DSA and coding interview problems regularly."
    )

    return suggestions


# -----------------------------
# INPUT SECTION
# -----------------------------
col1, col2 = st.columns(2)

with col1:

    uploaded_file = st.file_uploader(
        "📄 Upload Resume PDF",
        type="pdf"
    )

with col2:

    job_desc = st.text_area(
        "📋 Paste Job Description",
        height=250
    )


# -----------------------------
# ANALYZE BUTTON
# -----------------------------
if st.button("🚀 Analyze Resume"):

    if uploaded_file and job_desc:

        # Extract Resume Text
        resume_text = extract_text_from_pdf(uploaded_file)

        # Extract Skills
        resume_skills = extract_skills(resume_text)

        job_skills = extract_skills(job_desc)

        # Matched Skills
        matched_skills = list(
            set(resume_skills) & set(job_skills)
        )

        # Missing Skills
        missing_skills = list(
            set(job_skills) - set(resume_skills)
        )

        # Skill Score
        total = len(job_skills) if job_skills else 1

        skill_score = int(
            (len(matched_skills) / total) * 40
        )

        # ATS Score
        ats_score = calculate_ats(
            skill_score,
            resume_text,
            job_desc
        )

        # Eligibility
        eligible = (
            check_education(resume_text)
            and len(matched_skills) > 0
        )

        # -----------------------------
        # RESULTS SECTION
        # -----------------------------
        st.markdown("---")

        st.subheader("📊 Analysis Dashboard")

        # SCORE CARDS
        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric("ATS Score", f"{ats_score}%")

        with c2:
            st.metric(
                "Matched Skills",
                len(matched_skills)
            )

        with c3:

            if eligible:
                st.success("Eligible ✅")

            else:
                st.error("Not Eligible ❌")

        # PROGRESS BAR
        st.progress(ats_score / 100)

        # -----------------------------
        # MATCHED SKILLS
        # -----------------------------
        st.markdown("## ✅ Matched Skills")

        if matched_skills:

            for skill in matched_skills:
                st.success(skill)

        else:
            st.warning("No matched skills found")

        # -----------------------------
        # MISSING SKILLS
        # -----------------------------
        st.markdown("## ❌ Missing Skills")

        if missing_skills:

            for skill in missing_skills:
                st.error(skill)

        else:
            st.success("No missing skills")

        # -----------------------------
        # PROFILE ANALYSIS
        # -----------------------------
        st.markdown("## 🌟 Profile Strength Analysis")

        strengths = []
        weaknesses = []

        if check_experience(resume_text):

            strengths.append(
                "Internship experience detected"
            )

        else:

            weaknesses.append(
                "No internship experience detected"
            )

        if "github" in resume_text.lower():

            strengths.append(
                "GitHub profile included"
            )

        else:

            weaknesses.append(
                "GitHub profile missing"
            )

        if "project" in resume_text.lower():

            strengths.append(
                "Project experience available"
            )

        else:

            weaknesses.append(
                "Projects section missing"
            )

        for s in strengths:
            st.success(s)

        for w in weaknesses:
            st.warning(w)

        # -----------------------------
        # SMART SUGGESTIONS
        # -----------------------------
        st.markdown("## 💡 Smart Suggestions")

        suggestions = generate_suggestions(
            missing_skills,
            ats_score
        )

        for suggestion in suggestions:
            st.info(suggestion)

        # -----------------------------
        # CHART SECTION
        # -----------------------------
        st.markdown("## 📈 Skills Analytics")

        chart_data = pd.DataFrame({

            "Category": [
                "Matched",
                "Missing"
            ],

            "Count": [
                len(matched_skills),
                len(missing_skills)
            ]
        })

        fig = px.pie(
            chart_data,
            names="Category",
            values="Count",
            hole=0.5,
            color_discrete_sequence=[
                "#42a5f5",
                "#ef5350"
            ]
        )

        fig.update_layout(
            paper_bgcolor="#ffffff",
            plot_bgcolor="#ffffff",
            font=dict(size=18)
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # -----------------------------
        # RESUME SUMMARY
        # -----------------------------
        st.markdown("## 📄 Resume Summary")

        st.text_area(
            "Extracted Resume Text",
            resume_text,
            height=250
        )

    else:

        st.warning(
            "Please upload resume and paste job description."
        )