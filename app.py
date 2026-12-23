
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="CareerPath AI",
    page_icon="🎯",
    layout="wide"
)

# ---------------- CAREER DATABASE ----------------

career_data = {
    "Data Analyst": {
        "domain": "Data & Analytics",
        "skills": ["Python", "SQL", "Excel", "Power BI", "Statistics", "Data Visualization"]
    },
    "Business Analyst": {
        "domain": "Business & Management",
        "skills": ["Excel", "SQL", "Communication", "Problem Solving", "Power BI"]
    },
    "Python Developer": {
        "domain": "Software Development",
        "skills": ["Python", "OOP", "Git", "Problem Solving", "SQL"]
    },
    "Java Developer": {
        "domain": "Software Development",
        "skills": ["Java", "OOP", "SQL", "Git", "Problem Solving"]
    },
    "Web Developer": {
        "domain": "Software Development",
        "skills": ["HTML", "CSS", "JavaScript", "Python", "Git"]
    },
    "AI Engineer": {
        "domain": "Data & AI",
        "skills": ["Python", "Machine Learning", "Statistics", "SQL"]
    },
    "Machine Learning Engineer": {
        "domain": "Data & AI",
        "skills": ["Python", "Machine Learning", "Statistics", "Data Visualization"]
    },
    "Cloud Engineer": {
        "domain": "Cloud & IT",
        "skills": ["Cloud Computing", "Python", "Linux", "Networking"]
    },
    "Cybersecurity Analyst": {
        "domain": "Cybersecurity",
        "skills": ["Networking", "Linux", "Cybersecurity", "Problem Solving"]
    },
    "Network Engineer": {
        "domain": "Cloud & IT",
        "skills": ["Networking", "Linux", "Problem Solving", "Communication"]
    },
    "Database Administrator": {
        "domain": "Data & Analytics",
        "skills": ["SQL", "Database Management", "Python", "Problem Solving"]
    },
    "UI/UX Designer": {
        "domain": "Design",
        "skills": ["UI/UX Design", "Creativity", "Communication", "Problem Solving"]
    },
    "Mechanical Design Engineer": {
        "domain": "Core Engineering",
        "skills": ["CAD", "Problem Solving", "Communication", "Project Management"]
    },
    "Electrical Engineer": {
        "domain": "Core Engineering",
        "skills": ["Electrical Systems", "Problem Solving", "Communication", "Project Management"]
    },
    "Electronics Engineer": {
        "domain": "Core Engineering",
        "skills": ["Electronics", "Problem Solving", "Programming", "Communication"]
    },
    "Civil Design Engineer": {
        "domain": "Core Engineering",
        "skills": ["CAD", "Project Management", "Problem Solving", "Communication"]
    },
    "Financial Analyst": {
        "domain": "Finance",
        "skills": ["Excel", "Financial Analysis", "Statistics", "Communication"]
    },
    "Digital Marketing Analyst": {
        "domain": "Marketing",
        "skills": ["Digital Marketing", "Excel", "Data Visualization", "Communication"]
    },
    "HR Analyst": {
        "domain": "Business & Management",
        "skills": ["Excel", "Communication", "Data Visualization", "Problem Solving"]
    },
    "Project Coordinator": {
        "domain": "Business & Management",
        "skills": ["Project Management", "Communication", "Excel", "Problem Solving"]
    },
    "Operations Analyst": {
        "domain": "Business & Management",
        "skills": ["Excel", "SQL", "Problem Solving", "Communication"]
    },
    "Research Assistant": {
        "domain": "Research & Education",
        "skills": ["Research", "Statistics", "Communication", "Problem Solving"]
    }
}

all_skills = sorted(set(
    skill
    for career in career_data.values()
    for skill in career["skills"]
) | {
    "C", "C++", "JavaScript", "R", "Tableau",
    "Microsoft Office", "Teamwork", "Leadership",
    "Time Management", "Critical Thinking",
    "Presentation", "Agile", "Git"
})

departments = [
    "Computer Science Engineering",
    "Information Technology",
    "AI & Data Science",
    "AI & Machine Learning",
    "Electronics & Communication",
    "Electrical & Electronics",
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

education_options = [
    "Diploma",
    "Undergraduate",
    "Postgraduate",
    "Doctorate",
    "Other"
]

status_options = [
    "Currently studying",
    "Fresh graduate",
    "Working professional",
    "Career switcher",
    "Other"
]

domains = sorted(set(
    career["domain"] for career in career_data.values()
))

interest_options = [
    "Artificial Intelligence",
    "Data Analytics",
    "Software Development",
    "Web Development",
    "Cloud Computing",
    "Cybersecurity",
    "Project Management",
    "Business Management",
    "Finance",
    "Marketing",
    "Human Resources",
    "Core Engineering",
    "UI/UX Design",
    "Research",
    "Entrepreneurship",
    "Other"
]

# ---------------- HEADER ----------------

st.title("🎯 CareerPath AI")
st.subheader("Discover Your Career. Identify Your Skills. Build Your Future.")

st.write(
    "A career recommendation platform for students, graduates "
    "and working professionals from different educational backgrounds."
)

st.info(
    "You can explore careers beyond your current department. "
    "Your department does not limit your career opportunities."
)

# ---------------- APPLICATION FORM ----------------

with st.form("career_profile_form"):

    st.header("1. Personal & Educational Profile")

    name = st.text_input("Full Name")

    col1, col2 = st.columns(2)

    with col1:
        education = st.selectbox(
            "Highest Education Level",
            education_options
        )

        department = st.selectbox(
            "Department / Field of Study",
            departments
        )

        college = st.text_input(
            "College / University Name (Optional)"
        )

    with col2:
        graduation_year = st.number_input(
            "Graduation Year",
            min_value=2000,
            max_value=2100,
            value=2027
        )

        current_status = st.selectbox(
            "Current Status",
            status_options
        )

        experience = st.selectbox(
            "Professional Experience",
            [
                "No experience",
                "Less than 1 year",
                "1–3 years",
                "3–5 years",
                "More than 5 years"
            ]
        )

    st.divider()

    st.header("2. Career Preferences")

    col3, col4 = st.columns(2)

    with col3:
        preferred_domain = st.selectbox(
            "Preferred Career Domain",
            ["Explore All Domains"] + domains
        )

    with col4:
        preferred_career = st.selectbox(
            "Preferred Career",
            ["Explore All Careers"] + sorted(career_data.keys())
        )

    career_goal = st.selectbox(
        "Your Career Goal",
        [
            "Get my first job",
            "Improve my current skills",
            "Change my career",
            "Prepare for placements",
            "Explore career opportunities",
            "Grow in my current profession"
        ]
    )

    st.divider()

    st.header("3. Skills & Abilities")

    st.write(
        "Select all the skills you currently have. "
        "You can select more than one."
    )

    selected_skills = st.multiselect(
        "Your Current Skills",
        all_skills,
        placeholder="Search and select your skills"
    )

    st.divider()

    st.header("4. Certificates & Achievements")

    st.write(
        "Upload your certificates. You can select multiple files."
    )

    certificates = st.file_uploader(
        "Upload Certificates",
        type=["pdf", "png", "jpg", "jpeg"],
        accept_multiple_files=True,
        help="Accepted formats: PDF, PNG, JPG, JPEG"
    )

    st.divider()

    st.header("5. Academic & Personal Projects")

    st.write(
        "Upload your project reports, presentations or screenshots."
    )

    projects = st.file_uploader(
        "Upload Project Documents",
        type=["pdf", "docx", "pptx", "png", "jpg", "jpeg"],
        accept_multiple_files=True,
        help="Accepted formats: PDF, DOCX, PPTX, PNG, JPG, JPEG"
    )

    st.divider()

    st.header("6. Internship & Work Experience")

    st.write(
        "Upload internship certificates or experience documents, if available."
    )

    internships = st.file_uploader(
        "Upload Internship Documents",
        type=["pdf", "png", "jpg", "jpeg"],
        accept_multiple_files=True,
        help="Accepted formats: PDF, PNG, JPG, JPEG"
    )

    st.divider()

    st.header("7. Professional Interests")

    st.write(
        "Select the professional areas you are interested in. "
        "You do not need to write a paragraph."
    )

    professional_interests = st.multiselect(
        "Select Your Interests",
        interest_options,
        placeholder="Choose your areas of interest"
    )

    additional_interest = st.text_input(
        "Other Interest (Optional)",
        placeholder="Enter another interest if it is not listed"
    )

    st.divider()

    submit = st.form_submit_button(
        "🚀 Analyse My Career",
        use_container_width=True
    )

# ---------------- ANALYSIS ----------------

if submit:

    if not name.strip():
        st.error("Please enter your full name.")

    elif not selected_skills:
        st.warning("Please select at least one current skill.")

    else:

        # Select career options
        if preferred_career != "Explore All Careers":
            selected_careers = {
                preferred_career: career_data[preferred_career]
            }

        elif preferred_domain != "Explore All Domains":
            selected_careers = {
                name: data
                for name, data in career_data.items()
                if data["domain"] == preferred_domain
            }

        else:
            selected_careers = career_data

        # Calculate matching scores
        results = []

        for career, data in selected_careers.items():

            required = data["skills"]
            matched = [
                skill for skill in required
                if skill in selected_skills
            ]
            missing = [
                skill for skill in required
                if skill not in selected_skills
            ]

            score = round(
                (len(matched) / len(required)) * 100
            )

            results.append({
                "Career": career,
                "Domain": data["domain"],
                "Match Score": score,
                "Matched Skills": matched,
                "Missing Skills": missing
            })

        results = sorted(
            results,
            key=lambda x: x["Match Score"],
            reverse=True
        )

        top_results = results[:3]
        best = top_results[0]

        st.success("Your career profile has been analysed!")

        st.divider()

        st.header("📊 Your Career Analysis Dashboard")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Best Career Match",
            best["Career"]
        )

        col2.metric(
            "Compatibility Score",
            f'{best["Match Score"]}%'
        )

        col3.metric(
            "Skills Selected",
            len(selected_skills)
        )

        st.subheader("🏆 Top Career Recommendations")

        for index, result in enumerate(top_results, 1):

            with st.container(border=True):

                st.subheader(
                    f'{index}. {result["Career"]}'
                )

                st.caption(result["Domain"])

                st.progress(
                    result["Match Score"] / 100
                )

                st.write(
                    f'**Career Compatibility: {result["Match Score"]}%**'
                )

                st.write(
                    "**Matched Skills:**",
                    ", ".join(result["Matched Skills"])
                    if result["Matched Skills"]
                    else "No matching skills yet"
                )

                st.write(
                    "**Skills to Improve:**",
                    ", ".join(result["Missing Skills"])
                    if result["Missing Skills"]
                    else "You have all listed skills!"
                )

        st.divider()

        st.header("📈 Career Compatibility Chart")

        chart_df = pd.DataFrame([
            {
                "Career": item["Career"],
                "Match Score": item["Match Score"]
            }
            for item in top_results
        ])

        fig = px.bar(
            chart_df,
            x="Career",
            y="Match Score",
            color="Match Score",
            range_y=[0, 100],
            title="Top Career Compatibility Scores",
            text="Match Score"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.divider()

        st.header("🧭 Your Learning Roadmap")

        missing_skills = best["Missing Skills"]

        if missing_skills:

            st.write(
                f"To improve your profile for **{best['Career']}**, "
                "focus on learning these skills:"
            )

            for number, skill in enumerate(missing_skills, 1):
                st.write(f"{number}. {skill}")

            st.info(
                "Start with the fundamentals, practise through small "
                "projects, and build a portfolio."
            )

        else:

            st.success(
                "You already have all the skills listed for this career. "
                "Continue practising and building projects."
            )

        st.divider()

        st.header("👤 Profile Summary")

        st.write(f"**Name:** {name}")
        st.write(f"**Education:** {education}")
        st.write(f"**Department:** {department}")
        st.write(f"**College:** {college if college else 'Not provided'}")
        st.write(f"**Graduation Year:** {graduation_year}")
        st.write(f"**Current Status:** {current_status}")
        st.write(f"**Experience:** {experience}")
        st.write(f"**Career Goal:** {career_goal}")

        st.write(
            "**Professional Interests:**",
            ", ".join(professional_interests)
            if professional_interests else "Not provided"
        )

        if additional_interest.strip():
            st.write(
                "**Additional Interest:**",
                additional_interest
            )

        st.write(
            "**Certificates Uploaded:**",
            len(certificates)
        )

        st.write(
            "**Projects Uploaded:**",
            len(projects)
        )

        st.write(
            "**Internship Documents Uploaded:**",
            len(internships)
        )

        st.caption(
            "Uploaded files are accepted during this session. "
            "They are not permanently stored or automatically analysed "
            "by this version of the application."
        )

        st.divider()

        st.header("📥 Download Your Career Report")

        report = f"""
CAREERPATH AI - CAREER ANALYSIS REPORT

PERSONAL PROFILE
Name: {name}
Education: {education}
Department: {department}
College: {college}
Graduation Year: {graduation_year}
Current Status: {current_status}
Experience: {experience}

CAREER PREFERENCES
Career Goal: {career_goal}
Preferred Domain: {preferred_domain}
Preferred Career: {preferred_career}

CURRENT SKILLS
{", ".join(selected_skills)}

PROFESSIONAL INTERESTS
{", ".join(professional_interests)}
Additional Interest: {additional_interest}

UPLOADED DOCUMENTS
Certificates: {", ".join([f.name for f in certificates]) or "None"}
Projects: {", ".join([f.name for f in projects]) or "None"}
Internships: {", ".join([f.name for f in internships]) or "None"}

TOP CAREER RECOMMENDATIONS
"""

        for index, result in enumerate(top_results, 1):

            report += f"""

{index}. {result["Career"]}
Domain: {result["Domain"]}
Compatibility: {result["Match Score"]}%
Matched Skills: {", ".join(result["Matched Skills"])}
Skills to Improve: {", ".join(result["Missing Skills"])}
"""

        report += """

NOTE:
Career compatibility scores are based on a rule-based skill matching system.
Uploaded documents are not automatically read or analysed in this version.
"""

        st.download_button(
            label="⬇️ Download Career Report",
            data=report,
            file_name="CareerPath_AI_Report.txt",
            mime="text/plain",
            use_container_width=True
        )

st.divider()

st.caption(
    "CareerPath AI | Career Discovery & Skill Development Platform"
)

