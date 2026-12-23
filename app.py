
import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
import uuid
from datetime import datetime

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------
st.set_page_config(
    page_title="CareerPath AI | Career Discovery",
    page_icon="🎯",
    layout="wide"
)

# ----------------------------------
# DATABASE
# ----------------------------------
DB_NAME = "careerpath.db"

def get_connection():
    return sqlite3.connect(DB_NAME, timeout=10)

def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS visits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT,
                visit_date TEXT
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT,
                rating INTEGER,
                comment TEXT,
                created_at TEXT
            )
        """)

initialize_database()

# Count one visit per app session
if "visitor_session" not in st.session_state:
    st.session_state.visitor_session = str(uuid.uuid4())

    with get_connection() as conn:
        conn.execute(
            "INSERT INTO visits (session_id, visit_date) VALUES (?, ?)",
            (
                st.session_state.visitor_session,
                datetime.now().strftime("%Y-%m-%d")
            )
        )

# ----------------------------------
# CAREER SKILL DATABASE
# ----------------------------------
career_skills = {
    "Data Analyst": [
        "Python", "SQL", "Excel", "Power BI",
        "Statistics", "Data Visualization"
    ],
    "Data Scientist": [
        "Python", "SQL", "Machine Learning",
        "Statistics", "Data Visualization", "Pandas"
    ],
    "AI Engineer": [
        "Python", "Machine Learning", "Deep Learning",
        "Neural Networks", "TensorFlow", "SQL"
    ],
    "Web Developer": [
        "HTML", "CSS", "JavaScript",
        "Python", "GitHub", "React"
    ],
    "Business Analyst": [
        "Excel", "SQL", "Power BI",
        "Communication", "Statistics", "Problem Solving"
    ],
    "Project Manager": [
        "Communication", "Leadership", "Excel",
        "Agile", "Problem Solving", "Planning"
    ]
}

all_skills = sorted(set(
    skill
    for skills in career_skills.values()
    for skill in skills
))

# ----------------------------------
# CUSTOM DESIGN
# ----------------------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #071426, #102747);
    color: #ffffff;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}
h1, h2, h3 {
    color: #ffffff !important;
}
p, label, .stMarkdown {
    color: #d6e3f5;
}
.hero {
    background: linear-gradient(120deg, #12345b, #174b78);
    padding: 35px;
    border-radius: 20px;
    border: 1px solid #31577d;
    margin-bottom: 25px;
}
.hero h1 {
    font-size: 38px;
    margin-bottom: 8px;
}
.hero p {
    font-size: 16px;
}
.metric-card {
    background: #142b49;
    border: 1px solid #29486a;
    border-radius: 15px;
    padding: 20px;
    text-align: center;
    min-height: 120px;
}
.metric-card h2 {
    color: #55c5ff !important;
    font-size: 30px;
    margin: 5px;
}
.metric-card p {
    font-size: 13px;
    color: #bdcde0;
}
.result-card {
    background: #142b49;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #31577d;
    margin-bottom: 15px;
}
.section-title {
    color: #65caff;
    font-size: 22px;
    font-weight: 700;
    margin-top: 25px;
}
.stButton > button {
    background: linear-gradient(90deg, #1679bd, #27a5dc);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: 600;
}
.stButton > button:hover {
    background: #35b5ed;
    color: white;
}
div[data-testid="stMetric"] {
    background: #142b49;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #29486a;
}
hr {
    border-color: #29486a;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------------
# HEADER
# ----------------------------------
st.markdown("""
<div class="hero">
    <h1>🎯 CareerPath AI</h1>
    <p>Discover your career potential. Identify skill gaps.
    Build a smarter learning journey.</p>
    <p><b>AI & Data Science | Career Discovery Platform</b></p>
</div>
""", unsafe_allow_html=True)

# ----------------------------------
# NAVIGATION
# ----------------------------------
page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Career Analysis",
        "📊 Project Insights",
        "⭐ User Feedback",
        "ℹ️ About"
    ]
)

# ----------------------------------
# CAREER ANALYSIS
# ----------------------------------
if page == "🏠 Career Analysis":

    st.markdown("## Discover Your Career Path")
    st.write(
        "Enter your current skills and choose a career "
        "to understand your compatibility."
    )

    col1, col2 = st.columns(2)

    with col1:
        education = st.selectbox(
            "Education Level",
            [
                "School Student",
                "Diploma",
                "Undergraduate",
                "Postgraduate",
                "Other"
            ]
        )

    with col2:
        target_career = st.selectbox(
            "Target Career",
            list(career_skills.keys())
        )

    selected_skills = st.multiselect(
        "Select your existing technical and professional skills",
        all_skills,
        placeholder="Choose the skills you already know"
    )

    if st.button("🚀 Analyze My Career", use_container_width=True):

        required_skills = career_skills[target_career]

        matched_skills = [
            skill for skill in required_skills
            if skill in selected_skills
        ]

        missing_skills = [
            skill for skill in required_skills
            if skill not in selected_skills
        ]

        score = round(
            len(matched_skills) / len(required_skills) * 100
        )

        st.session_state.analysis = {
            "career": target_career,
            "education": education,
            "score": score,
            "matched": matched_skills,
            "missing": missing_skills
        }

    if "analysis" in st.session_state:

        result = st.session_state.analysis

        st.markdown("---")
        st.markdown("## Your Career Analysis")

        c1, c2, c3 = st.columns(3)

        c1.metric("Career Match", f"{result['score']}%")
        c2.metric("Matched Skills", len(result["matched"]))
        c3.metric("Skills to Learn", len(result["missing"]))

        st.progress(result["score"] / 100)

        if result["score"] >= 75:
            st.success("Strong skill alignment! Continue improving your expertise.")
        elif result["score"] >= 40:
            st.info("Good starting point! Focus on the missing skills.")
        else:
            st.warning("Your learning journey starts here. Build the foundational skills.")

        left, right = st.columns(2)

        with left:
            st.markdown("### ✅ Your Existing Skills")
            if result["matched"]:
                for skill in result["matched"]:
                    st.write(f"✓ {skill}")
            else:
                st.write("Start building your skill profile.")

        with right:
            st.markdown("### 📚 Skills to Develop")
            if result["missing"]:
                for skill in result["missing"]:
                    st.write(f"• {skill}")
            else:
                st.write("You have all the listed skills!")

        chart_data = pd.DataFrame({
            "Category": ["Matched Skills", "Skills to Learn"],
            "Count": [
                len(result["matched"]),
                len(result["missing"])
            ]
        })

        fig = px.pie(
            chart_data,
            names="Category",
            values="Count",
            hole=0.55,
            title="Your Skill Profile"
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### 🗺️ Recommended Learning Roadmap")

        roadmap = [
            "Step 1 – Strengthen your foundational knowledge.",
            "Step 2 – Practise the missing skills with small exercises.",
            "Step 3 – Build a practical project.",
            "Step 4 – Create a portfolio and document your work.",
            "Step 5 – Prepare for interviews and career opportunities."
        ]

        for item in roadmap:
            st.write("📌 " + item)

        report = f"""
CAREERPATH AI - CAREER ANALYSIS REPORT

Education: {result['education']}
Target Career: {result['career']}
Career Compatibility: {result['score']}%

Matched Skills:
{', '.join(result['matched']) or 'None'}

Skills to Develop:
{', '.join(result['missing']) or 'None'}

Recommended Learning Roadmap:
1. Strengthen foundational knowledge.
2. Practise missing skills.
3. Build a practical project.
4. Create a professional portfolio.
5. Prepare for interviews.

Note: This is a rule-based skill matching estimate,
not a guaranteed career prediction.
"""

        st.download_button(
            "📥 Download Career Report",
            data=report,
            file_name="CareerPath_AI_Report.txt",
            mime="text/plain",
            use_container_width=True
        )

# ----------------------------------
# PROJECT INSIGHTS
# ----------------------------------
elif page == "📊 Project Insights":

    st.markdown("## 📊 Project Analytics")

    with get_connection() as conn:
        total_visits = conn.execute(
            "SELECT COUNT(*) FROM visits"
        ).fetchone()[0]

        unique_visitors = conn.execute(
            "SELECT COUNT(DISTINCT session_id) FROM visits"
        ).fetchone()[0]

        feedback_data = pd.read_sql_query(
            "SELECT rating FROM feedback",
            conn
        )

        visit_data = pd.read_sql_query(
            """
            SELECT visit_date, COUNT(*) AS visits
            FROM visits
            GROUP BY visit_date
            ORDER BY visit_date
            """,
            conn
        )

    average_rating = (
        round(feedback_data["rating"].mean(), 1)
        if not feedback_data.empty else 0
    )

    total_reviews = len(feedback_data)

    a, b, c, d = st.columns(4)

    with a:
        st.markdown(
            f'<div class="metric-card"><h2>{total_visits}</h2>'
            '<p>Total Visits</p></div>',
            unsafe_allow_html=True
        )

    with b:
        st.markdown(
            f'<div class="metric-card"><h2>{unique_visitors}</h2>'
            '<p>Unique Sessions</p></div>',
            unsafe_allow_html=True
        )

    with c:
        st.markdown(
            f'<div class="metric-card"><h2>{average_rating}/5</h2>'
            '<p>Average Rating</p></div>',
            unsafe_allow_html=True
        )

    with d:
        st.markdown(
            f'<div class="metric-card"><h2>{total_reviews}</h2>'
            '<p>Total Reviews</p></div>',
            unsafe_allow_html=True
        )

    st.markdown("### 📈 Daily Visitor Activity")

    if not visit_data.empty:
        fig = px.line(
            visit_data,
            x="visit_date",
            y="visits",
            markers=True,
            title="Daily Website Visits"
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white",
            xaxis_title="Date",
            yaxis_title="Visits"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Visitor activity will appear here.")

    st.caption(
        "Unique visitors here represent app sessions, "
        "not verified individual people."
    )

# ----------------------------------
# USER FEEDBACK
# ----------------------------------
elif page == "⭐ User Feedback":

    st.markdown("## ⭐ Share Your Experience")

    st.write(
        "Your feedback helps improve CareerPath AI. "
        "Please rate your experience after trying the project."
    )

    with st.form("feedback_form"):

        rating = st.select_slider(
            "How would you rate CareerPath AI?",
            options=[1, 2, 3, 4, 5],
            value=5,
            format_func=lambda x: "⭐" * x
        )

        comment = st.text_area(
            "Share your suggestions or experience",
            placeholder="What did you like? What can be improved?"
        )

        submitted = st.form_submit_button(
            "Submit My Feedback",
            use_container_width=True
        )

        if submitted:

            with get_connection() as conn:
                conn.execute(
                    """
                    INSERT INTO feedback
                    (session_id, rating, comment, created_at)
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        st.session_state.visitor_session,
                        rating,
                        comment.strip(),
                        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    )
                )

            st.success("Thank you! Your feedback has been submitted.")
            st.balloons()

    with get_connection() as conn:
        reviews = pd.read_sql_query(
            """
            SELECT rating, comment, created_at
            FROM feedback
            ORDER BY id DESC
            LIMIT 20
            """,
            conn
        )

    st.markdown("---")
    st.markdown("### Community Feedback")

    if not reviews.empty:

        avg = round(reviews["rating"].mean(), 1)

        st.metric("Current Average Rating", f"⭐ {avg}/5")

        for _, review in reviews.iterrows():

            st.markdown(
                f"""
                <div class="result-card">
                    <h3>⭐ {int(review['rating'])}/5</h3>
                    <p>{review['comment'] if review['comment'] else 'Rating submitted.'}</p>
                    <small>{review['created_at']}</small>
                </div>
                """,
                unsafe_allow_html=True
            )

    else:
        st.info("Be the first to share your feedback!")

# ----------------------------------
# ABOUT
# ----------------------------------
elif page == "ℹ️ About":

    st.markdown("## About CareerPath AI")

    st.write("""
    CareerPath AI is a career discovery and skill matching
    platform designed to help learners understand their
    current skills and explore possible career directions.

    ### Key Features

    - Career compatibility estimation
    - Existing skill identification
    - Missing skill recommendations
    - Learning roadmap
    - Downloadable career report
    - Visitor analytics
    - User ratings and feedback

    ### Technology Stack

    - Python
    - Streamlit
    - Pandas
    - Plotly
    - SQLite

    ### Project Purpose

    To make career exploration and skill development
    more structured and accessible for learners.

    **Developed as an AI & Data Science student project.**
    """)

st.markdown("---")
st.markdown(
    "<center>© 2026 CareerPath AI | Learn. Analyse. Grow. 🚀</center>",
    unsafe_allow_html=True
)
