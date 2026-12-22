
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="CareerPath AI",
    page_icon="🎯",
    layout="wide"
)

career_skills = {
    "Data Analyst": ["Python", "SQL", "Excel", "Power BI", "Statistics"],
    "Python Developer": ["Python", "SQL", "Git", "OOP", "Problem Solving"],
    "AI Engineer": ["Python", "Machine Learning", "Deep Learning", "SQL", "Mathematics"],
    "Machine Learning Engineer": ["Python", "Machine Learning", "Statistics", "SQL", "Data Analysis"],
    "SQL Developer": ["SQL", "Database", "Python", "Excel", "Data Analysis"]
}

all_skills = sorted(set(
    skill for skills in career_skills.values()
    for skill in skills
))

learning_resources = {
    "Python": "Learn Python basics and practice coding.",
    "SQL": "Practice SELECT, JOIN and GROUP BY queries.",
    "Excel": "Learn formulas, charts and pivot tables.",
    "Power BI": "Build interactive Power BI dashboards.",
    "Statistics": "Study mean, median and probability.",
    "Git": "Learn Git and GitHub basics.",
    "OOP": "Understand classes and objects.",
    "Problem Solving": "Practice beginner coding problems.",
    "Machine Learning": "Learn supervised and unsupervised learning.",
    "Deep Learning": "Study neural networks.",
    "Mathematics": "Practice mathematics for AI.",
    "Database": "Learn database management.",
    "Data Analysis": "Practice analysing datasets."
}

st.title("🎯 CareerPath AI")
st.subheader("AI Resume Analyzer & Career Recommendation System")
st.write("Discover your skills, identify learning gaps and plan your career journey.")

st.divider()

st.header("👩‍🎓 Student Profile")

name = st.text_input("Enter your name")
education = st.selectbox(
    "Select your education",
    ["1st Year AI & DS", "2nd Year AI & DS",
     "3rd Year AI & DS", "4th Year AI & DS",
     "Other"]
)

career = st.selectbox(
    "Choose your target career",
    list(career_skills.keys())
)

skills = st.multiselect(
    "Select the skills you already know",
    all_skills
)

if st.button("🔍 Analyse My Career", type="primary"):

    if not name.strip():
        st.warning("Please enter your name.")
    else:
        required = career_skills[career]

        matched = [s for s in required if s in skills]
        missing = [s for s in required if s not in skills]

        score = round(len(matched) / len(required) * 100)

        st.divider()
        st.header("📊 Your Career Analysis")

        col1, col2, col3 = st.columns(3)

        col1.metric("Compatibility Score", f"{score}%")
        col2.metric("Skills Matched", len(matched))
        col3.metric("Skills to Learn", len(missing))

        st.progress(score / 100)

        st.subheader("✅ Your Existing Skills")
        if matched:
            st.write(", ".join(matched))
        else:
            st.write("No matching skills selected yet.")

        st.subheader("📚 Skills You Need to Learn")
        if missing:
            for skill in missing:
                st.write("🔹", skill)
        else:
            st.success("You have matched all listed skills!")

        st.subheader("📈 Skill Analysis Chart")

        chart_data = pd.DataFrame({
            "Category": ["Matched Skills", "Missing Skills"],
            "Count": [len(matched), len(missing)]
        })

        fig = px.pie(
            chart_data,
            names="Category",
            values="Count",
            hole=0.55,
            title="Your Career Skill Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("🗺️ Your Learning Roadmap")

        if missing:
            for i, skill in enumerate(missing, 1):
                with st.expander(f"Step {i}: Learn {skill}"):
                    st.write(learning_resources.get(skill, "Explore this skill."))
        else:
            st.success("Great work! Explore advanced skills for your career.")

        st.caption(
            "Note: This percentage measures matching skills only. "
            "It does not predict actual job selection."
        )

st.divider()
st.caption("CareerPath AI | Student Career Guidance Project")
