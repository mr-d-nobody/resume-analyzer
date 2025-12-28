import streamlit as st
from resume_parser import extract_text_from_pdf, clean_text
from matcher import calculate_match, weighted_skill_score, find_missing_skills

st.title("📄 AI Resume Analyzer")

job_family = st.selectbox(
    "Select Job Category",
    [
        "Tech / Engineering",
        "Business / MBA",
        "Marketing",
        "Finance",
        "Design",
        "HR"
    ]
)

resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_desc = st.text_area("Paste Job Description")

if resume_file and job_desc:
    resume_text = clean_text(extract_text_from_pdf(resume_file))
    job_desc = clean_text(job_desc)

    tfidf_score = calculate_match(resume_text, job_desc)

    family_map = {
        "Tech / Engineering": "data/skills_tech.txt",
        "Business / MBA": "data/skills_business.txt",
        "Marketing": "data/skills_marketing.txt",
        "Finance": "data/skills_finance.txt",
        "Design": "data/skills_design.txt",
        "HR": "data/skills_hr.txt"
    }

    skills = {}
    with open(family_map[job_family]) as f:
        for line in f:
            skill, weight = line.strip().split(":")
            skills[skill] = int(weight)

    skill_score = weighted_skill_score(resume_text, job_desc, skills)

    final_score = round((0.4 * tfidf_score) + (0.6 * skill_score), 2)


    missing_skills = find_missing_skills(
        resume_text,
        job_desc,
        skills.keys()
    )

    st.subheader("📊 Final Match Score")
    st.success(f"{final_score}%")

    st.subheader("🧠 TF-IDF Similarity Score")
    st.info(f"{tfidf_score}%")

    st.subheader("🧩 Skill Match Score")
    st.info(f"{skill_score}%")

    st.subheader("⚠️ Missing Skills")
    if missing_skills:
        st.warning(", ".join(missing_skills))
    else:
        st.success("No major skill gaps detected 🎉")
