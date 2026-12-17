import plotly.express as px
import streamlit as st

from job_matcher import load_roles, match_roles
from resume_parser import MAX_SIZE, extract_text
from roadmap_generator import generate_roadmap
from skill_extractor import extract_skills, load_skills
from text_cleaner import clean_text

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")
st.title("AI Resume Analyzer and Job Recommendation System")
st.caption("Scores are estimates for guidance only, not recruiter decisions. Resumes are processed in memory and not stored.")

skills = load_skills()
roles = load_roles()

file = st.file_uploader("Upload your resume (PDF or DOCX, max 5 MB)", type=["pdf", "docx"])
target = st.selectbox("Target role", roles["role"])

if file:
    if file.size > MAX_SIZE:
        st.error("File is larger than 5 MB.")
        st.stop()
    try:
        text = clean_text(extract_text(file, file.name))
    except Exception:
        st.error("This file could not be read.")
        st.stop()
    if not text:
        st.error("No text found. Scanned image resumes are not supported.")
        st.stop()

    found = extract_skills(text, skills)
    results = match_roles(text, found, roles)
    chosen = next(r for r in results if r["Role"] == target)
    roadmap = generate_roadmap(chosen["Missing"], skills)

    st.success(f"Analyzed: {file.name}")
    a, b, c = st.columns(3)
    a.metric("Match score", f"{chosen['Score']}%")
    b.metric("Skills detected", len(found))
    c.metric("Missing for role", len(chosen["Missing"]))

    st.subheader("Extracted skills")
    for category in sorted(set(found.values())):
        st.write(f"**{category}:** " + ", ".join(s for s, g in found.items() if g == category))

    st.subheader("Top 3 recommended roles")
    for i, r in enumerate(results[:3], 1):
        st.write(f"{i}. {r['Role']} - {r['Score']}%")

    st.plotly_chart(px.bar(results, x="Role", y="Score", range_y=[0, 100], title="Match score by role"))

    left, right = st.columns(2)
    left.subheader("Skills you have")
    left.write(", ".join(chosen["Matched"]) or "None")
    right.subheader("Missing skills")
    right.write(", ".join(chosen["Missing"]) or "None")

    st.subheader("Learning roadmap")
    for step in roadmap:
        st.write(step)

    report = "\n".join(
        ["RESUME ANALYSIS REPORT", f"Target role: {target}", f"Match score: {chosen['Score']}%",
         f"Skills found: {', '.join(found)}", f"Missing skills: {', '.join(chosen['Missing'])}",
         "Top roles: " + ", ".join(f"{r['Role']} ({r['Score']}%)" for r in results[:3]),
         "Roadmap:"] + roadmap
    )
    st.download_button("Download report", report, "analysis_report.txt")
