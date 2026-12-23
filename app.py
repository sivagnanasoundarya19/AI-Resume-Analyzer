
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="CareerPath AI",
    page_icon="🎯",
    layout="wide"
)

# ----------------------------------
# CAREER DATABASE
# ----------------------------------

career_data = {
    "Data Analyst": {
        "domain": "Data & Analytics",
        "skills": ["Python", "SQL", "Excel", "Power BI", "Statistics", "Data Visualization"],
        "soft": ["Analytical Thinking", "Communication"]
    },
    "Business Analyst": {
        "domain": "Business & Management",
        "skills": ["Excel", "SQL", "Power BI", "Business Analysis", "Data Visualization"],
        "soft": ["Communication", "Problem Solving", "Critical Thinking"]
    },
    "Python Developer": {
        "domain": "Software Development",
        "skills": ["Python", "SQL", "Git", "OOP", "Problem Solving"],
        "soft": ["Communication", "Teamwork"]
    },
    "Java Developer": {
        "domain": "Software Development",
        "skills": ["Java", "SQL", "OOP", "Git", "Problem Solving"],
        "soft": ["Teamwork", "Problem Solving"]
    },
    "Web Developer": {
        "domain": "Software Development",
        "skills": ["HTML", "CSS", "JavaScript", "Python", "Git"],
        "soft": ["Creativity", "Problem Solving"]
    },
    "AI Engineer": {
        "domain": "Data & AI",
        "skills": ["Python", "Machine Learning", "Deep Learning", "Mathematics", "Statistics"],
        "soft": ["Analytical Thinking", "Problem Solving"]
    },
    "Machine Learning Engineer": {
        "domain": "Data & AI",
        "skills": ["Python", "Machine Learning", "Statistics", "SQL", "Data Analysis"],
        "soft": ["Analytical Thinking", "Problem Solving"]
    },
    "Cloud Engineer": {
        "domain": "Cloud & IT",
        "skills": ["Linux", "Networking", "AWS", "Python", "Git"],
        "soft": ["Problem Solving", "Communication"]
    },
    "Cybersecurity Analyst": {
        "domain": "Cybersecurity",
        "skills": ["Networking", "Linux", "Cybersecurity", "Python", "SQL"],
        "soft": ["Critical Thinking", "Problem Solving"]
    },
    "Network Engineer": {
        "domain": "Cloud & IT",
        "skills": ["Networking", "Linux", "Cybersecurity", "Problem Solving"],
        "soft": ["Communication", "Teamwork"]
    },
    "Database Administrator": {
        "domain": "Cloud & IT",
        "skills": ["SQL", "Database Management", "Python", "Linux"],
        "soft": ["Problem Solving", "Attention to Detail"]
    },
    "UI/UX Designer": {
        "domain": "Design",
        "skills": ["UI/UX Design", "Figma", "HTML", "CSS"],
        "soft": ["Creativity", "Communication"]
    },
    "Mechanical Design Engineer": {
        "domain": "Core Engineering",
        "skills": ["AutoCAD", "SolidWorks", "Engineering Design", "Mathematics"],
        "soft": ["Problem Solving", "Teamwork"]
    },
    "Electrical Engineer": {
        "domain": "Core Engineering",
        "skills": ["Electrical Circuits", "MATLAB", "Mathematics", "Engineering Design"],
        "soft": ["Problem Solving", "Teamwork"]
    },
    "Electronics Engineer": {
        "domain": "Core Engineering",
        "skills": ["Electronics", "Embedded Systems", "C Programming", "MATLAB"],
        "soft": ["Analytical Thinking", "Problem Solving"]
    },
    "Civil Design Engineer": {
        "domain": "Core Engineering",
        "skills": ["AutoCAD", "Civil Design", "Engineering Design", "Mathematics"],
        "soft": ["Teamwork", "Communication"]
    },
    "Financial Analyst": {
        "domain": "Finance",
        "skills": ["Excel", "Financial Analysis", "Accounting", "Statistics"],
        "soft": ["Analytical Thinking", "Attention to Detail"]
    },
    "Digital Marketing Analyst": {
        "domain": "Marketing",
        "skills": ["Digital Marketing", "SEO", "Excel", "Data Analysis"],
        "soft": ["Creativity", "Communication"]
    },
    "HR Analyst": {
        "domain": "Business & Management",
        "skills": ["Excel", "HR Management", "Data Analysis"],
        "soft": ["Communication", "Teamwork"]
    },
    "Project Coordinator": {
        "domain": "Business & Management",
        "skills": ["Project Management", "Excel", "Agile", "Communication"],
        "soft": ["Leadership", "Teamwork", "Problem Solving"]
    },
    "Operations Analyst": {
        "domain": "Business & Management",
        "skills": ["Excel", "Data Analysis", "SQL", "Business Analysis"],
        "soft": ["Analytical Thinking", "Communication"]
    },
    "Research Assistant": {
        "domain": "Research & Education",
        "skills": ["Research", "Statistics", "Excel", "Data Analysis"],
        "soft": ["Critical Thinking", "Communication"]
    }
}

# ----------------------------------
# LEARNING RESOURCES
# ----------------------------------

resources = {
    "Python": "Learn Python fundamentals, functions and practical projects.",
    "SQL": "Practice SELECT, JOIN, GROUP BY and subqueries.",
    "Excel": "Learn formulas, Pivot Tables and data visualization.",
    "Power BI": "Build interactive dashboards and reports.",
    "Statistics": "Study probability, averages and statistical analysis.",
    "Machine Learning": "Explore supervised and unsupervised learning.",
    "Deep Learning": "Understand neural networks and deep learning.",
    "Java": "Learn Java fundamentals and object-oriented programming.",
    "OOP": "Study classes, objects, inheritance and polymorphism.",
    "Git": "Practice version control using Git and GitHub.",
    "Problem Solving": "Practice logical thinking and coding exercises.",
    "HTML": "Learn webpage structure and semantic HTML.",
    "CSS": "Learn styling, layouts and responsive design.",
    "JavaScript": "Practice JavaScript and interactive web development.",
    "Data Visualization": "Learn charts, dashboards and storytelling with data.",
    "Linux": "Practice Linux commands and operating system basics.",
    "Networking": "Study computer networks and communication protocols.",
    "AWS": "Explore cloud computing fundamentals.",
    "Cybersecurity": "Learn security fundamentals and ethical practices.",
    "Database Management": "Study database design and administration.",
    "UI/UX Design": "Learn user research and interface design.",
    "Figma": "Practice interface prototyping using Figma.",
    "AutoCAD": "Learn technical drawings and CAD fundamentals.",
    "SolidWorks": "Practice 3D modelling and mechanical design.",
    "Engineering Design": "Study engineering design principles.",
    "Electrical Circuits": "Practice circuit analysis fundamentals.",
    "MATLAB": "Learn MATLAB programming and simulations.",
    "Electronics": "Study electronic components and circuits.",
    "Embedded Systems": "Learn microcontrollers and embedded concepts.",
    "C Programming": "Practice C programming fundamentals.",
    "Financial Analysis": "Learn financial statements and analysis.",
    "Accounting": "Study accounting principles and financial reporting.",
    "Digital Marketing": "Explore online marketing strategies.",
    "SEO": "Learn search engine optimization fundamentals.",
    "HR Management": "Study recruitment and human resource management.",
    "Project Management": "Learn project planning and management.",
    "Agile": "Understand Agile methods and Scrum fundamentals.",
    "Business Analysis": "Learn business requirements and process analysis.",
    "Civil Design": "Study structural and civil engineering design.",
    "Research": "Practice research methods and technical documentation.",
    "Communication": "Improve professional communication skills.",
    "Teamwork": "Develop collaboration and team coordination skills.",
    "Leadership": "Practice leadership and decision-making.",
    "Critical Thinking": "Develop logical evaluation and reasoning.",
    "Creativity": "Practice creative thinking and idea development.",
    "Analytical Thinking": "Improve data interpretation and analytical reasoning.",
    "Attention to Detail": "Develop accuracy and careful review habits."
}

all_skills = sorted(set(
    skill
    for career in career_data.values()
    for skill in career["skills"] + career["soft"]
))

domains = sorted(set(
    item["domain"] for item in career_data.values()
))

# ----------------------------------
# HEADER
# ----------------------------------

st.title("🎯 CareerPath AI")
st.subheader("Multi-Disciplinary Career Intelligence Platform")

st.write(
    "Explore career opportunities, evaluate your skills, "
    "identify learning gaps and build a personalized career roadmap."
)

st.info(
    "Designed for college students, fresh graduates "
    "and working professionals across multiple disciplines."
)

st.divider()

# ----------------------------------
# USER PROFILE
# ----------------------------------

st.header("👤 Professional Profile")

with st.form("career_profile"):

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Full Name")

        education_level = st.selectbox(
            "Education Level",
            [
                "Diploma",
                "Undergraduate",
                "Postgraduate",
                "Doctorate",
                "Other"
            ]
        )

        department = st.selectbox(
            "Department / Degree",
            [
                "Computer Science Engineering",
                "Information Technology",
                "Artificial Intelligence & Data Science",
                "Artificial Intelligence & Machine Learning",
                "Electronics & Communication Engineering",
                "Electrical & Electronics Engineering",
                "Mechanical Engineering",
                "Civil Engineering",
                "Biotechnology",
                "B.Sc Computer Science",
                "B.Sc Mathematics",
                "B.Sc Physics",
                "B.Com",
                "BBA",
                "MBA",
                "BA",
                "Other"
            ]
        )

        institution = st.text_input("College / University (Optional)")

        graduation_year = st.selectbox(
            "Graduation Year",
            ["Not applicable"] + [str(y) for y in range(2020, 2036)]
        )

    with col2:
        employment = st.selectbox(
            "Current Status",
            [
                "College Student",
                "Fresher",
                "Employed",
                "Career Switcher",
                "Postgraduate Student"
            ]
        )

        experience = st.selectbox(
            "Professional Experience",
            [
                "No experience",
                "Less than 1 year",
                "1–2 years",
                "3–5 years",
                "More than 5 years"
            ]
        )

        domain = st.selectbox(
            "Preferred Career Domain",
            ["Explore All Domains"] + domains
        )

        target_career = st.selectbox(
            "Preferred Career",
            ["Explore All Careers"] + sorted(career_data.keys())
        )

        career_goal = st.selectbox(
            "Primary Career Goal",
            [
                "Campus Placement",
                "First Job",
                "Career Growth",
                "Career Change",
                "Higher Studies",
                "Skill Development"
            ]
        )

    st.divider()

    st.subheader("🧠 Skills & Experience")

    technical_skills = st.multiselect(
        "Select your technical / professional skills",
        all_skills
    )

    projects = st.text_area(
        "Projects / Practical Experience",
        placeholder="Describe your projects or practical work."
    )

    internships = st.text_area(
        "Internships / Work Experience",
        placeholder="Mention your internship or work experience."
    )

    certifications = st.text_area(
        "Certifications / Courses",
        placeholder="Mention certificates or completed courses."
    )

    interests = st.text_area(
        "Professional Interests",
        placeholder="Mention the fields or activities you enjoy."
    )

    submitted = st.form_submit_button(
        "🚀 Analyse My Career",
        type="primary",
        use_container_width=True
    )

# ----------------------------------
# CAREER ANALYSIS
# ----------------------------------

if submitted:

    if not name.strip():
        st.warning("Please enter your full name.")

    elif not technical_skills:
        st.warning("Please select at least one skill to continue.")

    else:

        st.success(f"Welcome, {name}! Your career analysis is ready.")

        st.divider()
        st.header("📊 Professional Career Dashboard")

        st.subheader("Profile Summary")

        p1, p2, p3 = st.columns(3)

        p1.metric("Education", education_level)
        p2.metric("Department", department)
        p3.metric("Career Status", employment)

        st.write("**Career Goal:**", career_goal)
        st.write("**Preferred Domain:**", domain)

        # Career recommendations

        selected_careers = {}

        for career_name, details in career_data.items():

            if domain != "Explore All Domains" and details["domain"] != domain:
                continue

            required = details["skills"] + details["soft"]
            matched = [s for s in required if s in technical_skills]
            missing = [s for s in required if s not in technical_skills]

            score = round(len(matched) / len(required) * 100)

            selected_careers[career_name] = {
                "domain": details["domain"],
                "score": score,
                "matched": matched,
                "missing": missing,
                "required": required
            }

        if target_career != "Explore All Careers":
            selected_careers = {
                target_career: selected_careers[target_career]
            }

        ranked = sorted(
            selected_careers.items(),
            key=lambda x: x[1]["score"],
            reverse=True
        )

        if not ranked:
            st.warning("No careers available in the selected domain.")
        else:

            st.subheader("🏆 Career Recommendations")

            for index, (career_name, details) in enumerate(ranked[:3], 1):

                with st.container(border=True):

                    st.markdown(f"### {index}. {career_name}")

                    st.write("**Domain:**", details["domain"])

                    st.metric(
                        "Skill Compatibility",
                        f'{details["score"]}%'
                    )

                    st.progress(details["score"] / 100)

                    st.write(
                        "**Matched Skills:**",
                        ", ".join(details["matched"]) or "None yet"
                    )

                    st.write(
                        "**Skills to Develop:**",
                        ", ".join(details["missing"]) or "All listed skills matched"
                    )

            # Selected career details

            st.divider()
            st.header("📈 Detailed Skill Analysis")

            if target_career != "Explore All Careers":
                analysis_career = target_career
            else:
                analysis_career = ranked[0][0]

            details = selected_careers[analysis_career]

            c1, c2, c3 = st.columns(3)

            c1.metric("Compatibility", f'{details["score"]}%')
            c2.metric("Skills Matched", len(details["matched"]))
            c3.metric("Skills Missing", len(details["missing"]))

            chart_data = pd.DataFrame({
                "Skill Category": ["Matched Skills", "Missing Skills"],
                "Count": [
                    len(details["matched"]),
                    len(details["missing"])
                ]
            })

            if chart_data["Count"].sum() > 0:

                fig = px.pie(
                    chart_data,
                    names="Skill Category",
                    values="Count",
                    hole=0.55,
                    title=f"Skill Distribution – {analysis_career}"
                )

                st.plotly_chart(fig, use_container_width=True)

            st.subheader("📚 Personalized Learning Roadmap")

            if details["missing"]:

                for i, skill in enumerate(details["missing"], 1):

                    with st.expander(f"Step {i}: Develop {skill}"):

                        st.write(
                            resources.get(
                                skill,
                                "Explore learning resources and practical exercises."
                            )
                        )

            else:
                st.success("All listed skills are matched! Explore advanced learning opportunities.")

            # Experience summary

            st.divider()
            st.header("💼 Experience & Portfolio Summary")

            st.write("**Projects:**", projects or "Not provided")
            st.write("**Internships:**", internships or "Not provided")
            st.write("**Certifications:**", certifications or "Not provided")
            st.write("**Interests:**", interests or "Not provided")

            st.info(
                "Your recommendations are based on the selected skills "
                "and career requirements. Department does not restrict "
                "career choices. Compatibility percentages are skill-match "
                "scores, not job selection probabilities."
            )

            report = f"""
CAREERPATH AI - CAREER REPORT

Name: {name}
Education: {education_level}
Department: {department}
Institution: {institution}
Graduation Year: {graduation_year}
Employment Status: {employment}
Experience: {experience}
Career Goal: {career_goal}

CAREER RECOMMENDATIONS
"""

            for career_name, result in ranked[:3]:
                report += (
                    f"\n{career_name}: {result['score']}% skill match"
                    f"\nMatched: {', '.join(result['matched'])}"
                    f"\nMissing: {', '.join(result['missing'])}\n"
                )

            st.download_button(
                "📥 Download Career Analysis Report",
                data=report,
                file_name="CareerPath_AI_Report.txt",
                mime="text/plain",
                use_container_width=True
            )

st.divider()

st.caption(
    "CareerPath AI | Multi-Disciplinary Career Guidance Platform | "
    "Built with Python, Streamlit, Pandas and Plotly"
)
