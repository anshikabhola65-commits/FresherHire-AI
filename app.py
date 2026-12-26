
import streamlit as st
from pypdf import PdfReader
from datetime import datetime, date
import sqlite3
import pandas as pd

# ==========================================
# 1. PAGE SETTINGS
# ==========================================

st.set_page_config(
    page_title="FresherHire AI",
    page_icon="💼",
    layout="wide"
)

# ==========================================
# 2. DATABASE SETUP
# ==========================================

DB_NAME = "fresherhire.db"


def create_database():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            job_role TEXT NOT NULL,
            application_date TEXT NOT NULL,
            status TEXT NOT NULL,
            notes TEXT
        )
    """)
    conn.commit()
    conn.close()


def add_application(company, job_role, application_date, status, notes):
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""
        INSERT INTO applications
        (company, job_role, application_date, status, notes)
        VALUES (?, ?, ?, ?, ?)
    """, (company, job_role, application_date, status, notes))
    conn.commit()
    conn.close()


def get_applications():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query(
        "SELECT * FROM applications ORDER BY id DESC",
        conn
    )
    conn.close()
    return df


def delete_application(application_id):
    conn = sqlite3.connect(DB_NAME)
    conn.execute(
        "DELETE FROM applications WHERE id = ?",
        (int(application_id),)
    )
    conn.commit()
    conn.close()


create_database()

# ==========================================
# 3. DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background-color: #111c32;
}
h1, h2, h3 {
    color: #f8fafc;
}
p, label {
    color: #cbd5e1;
}
[data-testid="stMetric"] {
    background-color: #17243b;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #263957;
}
.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}
.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 4. SKILLS DATABASE
# ==========================================

skills_list = [
    "Python", "SQL", "Excel", "Power BI", "Pandas",
    "NumPy", "Machine Learning", "Data Analysis",
    "Statistics", "Tableau", "Java", "C++",
    "HTML", "CSS", "JavaScript", "MySQL",
    "PostgreSQL", "Communication",
    "Data Visualization", "Deep Learning"
]

# ==========================================
# 5. INTERVIEW QUESTIONS
# ==========================================

role_questions = {
    "Data Analyst": [
        "What is data analysis?",
        "What is the difference between WHERE and HAVING in SQL?",
        "What is a Pivot Table in Excel?",
        "What is data cleaning?",
        "How do you handle missing values?"
    ],
    "Python Developer": [
        "What are Python lists and tuples?",
        "What is a dictionary in Python?",
        "What are functions?",
        "What is object-oriented programming?",
        "What is exception handling?"
    ],
    "AI/ML Intern": [
        "What is Artificial Intelligence?",
        "What is Machine Learning?",
        "What is supervised learning?",
        "What is overfitting?",
        "What is a training dataset?"
    ],
    "Data Science Intern": [
        "What is Data Science?",
        "What is the difference between NumPy and Pandas?",
        "What is exploratory data analysis?",
        "What is correlation?",
        "Why is data preprocessing important?"
    ],
    "Other": [
        "Tell me about yourself.",
        "What are your technical skills?",
        "Describe a project you have worked on.",
        "How do you solve problems?",
        "Why are you interested in this role?"
    ]
}

skill_questions = {
    "Python": "What are the main features of Python?",
    "SQL": "Explain INNER JOIN and LEFT JOIN.",
    "Excel": "What are VLOOKUP and XLOOKUP?",
    "Power BI": "What is a dashboard in Power BI?",
    "Pandas": "What is a DataFrame?",
    "NumPy": "What is a NumPy array?",
    "Machine Learning": "What is the difference between classification and regression?",
    "Data Analysis": "What are the main steps in data analysis?",
    "Statistics": "What is the difference between mean, median and mode?",
    "Tableau": "What is the purpose of Tableau?",
    "Java": "What is the difference between JDK and JRE?",
    "C++": "What is a class in C++?",
    "HTML": "What is the purpose of HTML?",
    "CSS": "What is the difference between class and ID?",
    "JavaScript": "What is JavaScript used for?",
    "MySQL": "What is a primary key in MySQL?",
    "PostgreSQL": "What is PostgreSQL?",
    "Communication": "How do you explain a technical concept to a non-technical person?",
    "Data Visualization": "Why is data visualization important?",
    "Deep Learning": "What is an artificial neural network?"
}

# ==========================================
# 6. SIDEBAR
# ==========================================

with st.sidebar:
    st.title("💼 FresherHire AI")
    st.caption("YOUR PERSONAL CAREER ASSISTANT")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Resume Analyzer",
            "Application Tracker",
            "About Project"
        ]
    )

    st.divider()
    st.write("**Project Status**")
    st.success("Application Active")
    st.caption("Version 5.0 | Portfolio Project")

# ==========================================
# 7. DASHBOARD
# ==========================================

if page == "Dashboard":

    st.title("Welcome to FresherHire AI 👋")
    st.write(
        "Your personal space for resume analysis "
        "and interview preparation."
    )

    st.divider()

    applications = get_applications()
    total = len(applications)

    st.subheader("Platform Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Main Features", "9")
    col2.metric("Supported Roles", "5")
    col3.metric("Applications Tracked", total)

    st.divider()

    st.subheader("What can you do?")

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            "📄 **Resume Analysis**\n\n"
            "Upload your PDF resume and extract its content."
        )
        st.info(
            "🎯 **Job Matching**\n\n"
            "Compare resume skills with job requirements."
        )

    with col2:
        st.info(
            "🧠 **Skill Gap Analysis**\n\n"
            "Identify skills to develop."
        )
        st.info(
            "💬 **Interview Preparation**\n\n"
            "Get role-based interview questions."
        )

    st.divider()

    st.header("📊 Application Analytics")

    if total > 0:

        # STATUS METRICS

        status_order = [
            "Applied", "Interview", "Selected", "Rejected"
        ]

        status_counts = (
            applications["status"]
            .value_counts()
            .reindex(status_order, fill_value=0)
        )

        st.subheader("Applications by Status")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Applied", int(status_counts["Applied"]))
        col2.metric("Interview", int(status_counts["Interview"]))
        col3.metric("Selected", int(status_counts["Selected"]))
        col4.metric("Rejected", int(status_counts["Rejected"]))

        st.divider()

        
        # COMPACT SIDE-BY-SIDE CHARTS

        chart_col1, chart_col2 = st.columns(2)

        # PIE CHART

        with chart_col1:

            st.subheader("Application Status")

            pie_data = pd.DataFrame({
                "Status": status_order,
                "Applications": [
                    int(status_counts[s])
                    for s in status_order
                ]
            })

            pie_data = pie_data[
                pie_data["Applications"] > 0
            ]

            pie_spec = {
                "width": 250,
                "height": 220,
                "mark": {
                    "type": "arc",
                    "innerRadius": 45,
                    "outerRadius": 95
                },
                "encoding": {
                    "theta": {
                        "field": "Applications",
                        "type": "quantitative"
                    },
                    "color": {
                        "field": "Status",
                        "type": "nominal",
                        "legend": {
                            "title": "Status",
                            "labelFontSize": 13,
                            "titleFontSize": 14
                        }
                    },
                    "tooltip": [
                        {"field": "Status", "type": "nominal"},
                        {
                            "field": "Applications",
                            "type": "quantitative"
                        }
                    ]
                },
                "config": {
                    "view": {"stroke": None},
                    "background": "#0b1120"
                }
            }

            st.vega_lite_chart(
                pie_data,
                pie_spec,
                use_container_width=False
            )

        # BAR CHART

        with chart_col2:

            st.subheader("Company Applications")

            company_counts = (
                applications["company"]
                .value_counts()
                .rename_axis("Company")
                .reset_index(name="Applications")
            )

            st.bar_chart(
                company_counts.set_index("Company"),
                height=280,
                use_container_width=True
            )

        st.divider()


        # RECENT APPLICATIONS

        st.subheader("Recent Applications")

        st.dataframe(
            applications[
                [
                    "company",
                    "job_role",
                    "application_date",
                    "status"
                ]
            ].head(5),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info(
            "No applications available yet. "
            "Add your first application in Application Tracker."
        )

    st.divider()
    st.success("Use the sidebar to explore all project features.")

# ==========================================
# 8. RESUME ANALYZER
# ==========================================

elif page == "Resume Analyzer":

    st.title("📄 Resume Analyzer")

    st.write(
        "Upload your resume and compare it "
        "with your target job."
    )

    st.divider()

    st.subheader("1. Candidate Profile")

    name = st.text_input("Candidate Name")

    role = st.selectbox(
        "Preferred Job Role",
        [
            "Data Analyst",
            "Python Developer",
            "AI/ML Intern",
            "Data Science Intern",
            "Other"
        ]
    )

    st.divider()

    st.subheader("2. Upload Resume")

    resume = st.file_uploader(
        "Upload your resume in PDF format",
        type=["pdf"]
    )

    st.divider()

    st.subheader("3. Job Description")

    job_description = st.text_area(
        "Paste the job description",
        placeholder="Paste the job requirements here...",
        height=180
    )

    if st.button("🚀 Analyse My Resume", type="primary"):

        if not name.strip():
            st.warning("Please enter your name.")

        elif resume is None:
            st.warning("Please upload your resume.")

        elif not job_description.strip():
            st.warning("Please paste a job description.")

        else:

            try:
                reader = PdfReader(resume)
                extracted_text = ""

                for page_pdf in reader.pages:
                    extracted_text += (
                        page_pdf.extract_text() or ""
                    )

                if not extracted_text.strip():
                    st.error("No readable text found in this PDF.")

                else:

                    resume_skills = [
                        skill for skill in skills_list
                        if skill.lower() in extracted_text.lower()
                    ]

                    job_skills = [
                        skill for skill in skills_list
                        if skill.lower() in job_description.lower()
                    ]

                    matched_skills = [
                        skill for skill in job_skills
                        if skill in resume_skills
                    ]

                    missing_skills = [
                        skill for skill in job_skills
                        if skill not in resume_skills
                    ]

                    if job_skills:
                        match_percentage = (
                            len(matched_skills) / len(job_skills)
                        ) * 100
                    else:
                        match_percentage = 0

                    interview_questions = role_questions.get(
                        role, role_questions["Other"]
                    ).copy()

                    for skill in matched_skills:
                        if skill in skill_questions:
                            question = skill_questions[skill]
                            if question not in interview_questions:
                                interview_questions.append(question)

                    interview_questions = interview_questions[:10]

                    feedback = []

                    if len(extracted_text.split()) < 100:
                        feedback.append(
                            "Your resume contains limited text. "
                            "Consider adding relevant details."
                        )

                    if not any(
                        word in extracted_text.lower()
                        for word in ["education", "qualification"]
                    ):
                        feedback.append(
                            "Consider adding a clearly labelled "
                            "education section."
                        )

                    if not any(
                        word in extracted_text.lower()
                        for word in ["project", "projects"]
                    ):
                        feedback.append(
                            "Add a projects section describing "
                            "your practical work."
                        )

                    if not any(
                        word in extracted_text.lower()
                        for word in ["experience", "internship"]
                    ):
                        feedback.append(
                            "If applicable, include relevant "
                            "internship or experience details."
                        )

                    if missing_skills:
                        feedback.append(
                            "Review the job requirements and develop "
                            "relevant missing skills: "
                            + ", ".join(missing_skills)
                        )

                    if not feedback:
                        feedback.append(
                            "Your resume contains useful sections "
                            "and matching skills. Keep it updated."
                        )

                    st.session_state["analysis"] = {
                        "name": name,
                        "role": role,
                        "resume_name": resume.name,
                        "resume_skills": resume_skills,
                        "job_skills": job_skills,
                        "matched_skills": matched_skills,
                        "missing_skills": missing_skills,
                        "match_percentage": match_percentage,
                        "feedback": feedback,
                        "questions": interview_questions,
                        "extracted_text": extracted_text
                    }

                    st.success(
                        "Resume analysis completed successfully!"
                    )

            except Exception as e:
                st.error(f"Something went wrong: {e}")
                st.session_state.pop("analysis", None)

    # DISPLAY ANALYSIS RESULTS

    if "analysis" in st.session_state:

        result = st.session_state["analysis"]

        st.divider()
        st.header("📊 Analysis Dashboard")

        st.write(f"**Candidate:** {result['name']}")
        st.write(f"**Preferred Role:** {result['role']}")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Job Match",
            f"{result['match_percentage']:.1f}%"
        )
        col2.metric(
            "Matching Skills",
            len(result["matched_skills"])
        )
        col3.metric(
            "Missing Skills",
            len(result["missing_skills"])
        )

        st.progress(
            int(result["match_percentage"])
        )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("✅ Matching Skills")
            if result["matched_skills"]:
                for skill in result["matched_skills"]:
                    st.success(skill)
            else:
                st.info("No matching skills found.")

        with col2:
            st.subheader("⚠️ Missing Skills")
            if result["missing_skills"]:
                for skill in result["missing_skills"]:
                    st.warning(skill)
            else:
                st.success("No recognised skill gaps found.")

        st.divider()

        st.header("🧠 Resume Skills Detected")
        st.write(
            ", ".join(result["resume_skills"]) or "None detected"
        )

        st.divider()

        st.header("🎯 Skill Gap Analysis")

        for skill in result["missing_skills"]:
            st.write(f"Consider developing: **{skill}**")

        if not result["missing_skills"]:
            st.success("No recognised skill gaps found.")

        st.divider()

        st.header("💬 Interview Preparation")

        for number, question in enumerate(
            result["questions"], start=1
        ):
            st.write(f"**Q{number}.** {question}")

        st.caption(
            "Questions are selected from a predefined question bank."
        )

        st.divider()

        st.header("📝 Resume Feedback")

        for suggestion in result["feedback"]:
            st.info(suggestion)

        with st.expander("View Extracted Resume Text"):
            st.text_area(
                "Resume Content",
                result["extracted_text"],
                height=300,
                disabled=True
            )

        st.divider()

        st.header("📥 Download Analysis Report")

        report = f"""
FRESHERHIRE AI - RESUME ANALYSIS REPORT

Candidate Name: {result['name']}
Preferred Role: {result['role']}
Resume: {result['resume_name']}

Job Match Percentage: {result['match_percentage']:.1f}%

Resume Skills:
{', '.join(result['resume_skills']) or 'None detected'}

Matching Skills:
{', '.join(result['matched_skills']) or 'None'}

Missing Skills:
{', '.join(result['missing_skills']) or 'None'}

Resume Feedback:
{chr(10).join('- ' + item for item in result['feedback'])}

Interview Questions:
{chr(10).join(str(i + 1) + '. ' + q for i, q in enumerate(result['questions']))}

NOTE:
This prototype uses keyword-based matching and rule-based feedback.
It does not yet use a connected AI model.

Generated by FresherHire AI
Date: {datetime.now().strftime('%d-%m-%Y')}
"""

        st.download_button(
            "Download My Resume Report",
            data=report,
            file_name="FresherHire_Resume_Report.txt",
            mime="text/plain"
        )

# ==========================================
# 9. APPLICATION TRACKER
# ==========================================

elif page == "Application Tracker":

    st.title("📋 Job Application Tracker")

    st.write(
        "Keep track of your job applications in one place."
    )

    st.divider()

    st.subheader("Add a New Application")

    with st.form("application_form"):

        company = st.text_input("Company Name")
        job_role = st.text_input("Job Role")

        application_date = st.date_input(
            "Application Date",
            value=date.today()
        )

        status = st.selectbox(
            "Application Status",
            ["Applied", "Interview", "Selected", "Rejected"]
        )

        notes = st.text_area("Notes (Optional)")

        submitted = st.form_submit_button("Save Application")

        if submitted:

            if not company.strip() or not job_role.strip():
                st.error(
                    "Please enter both company name and job role."
                )

            else:
                add_application(
                    company.strip(),
                    job_role.strip(),
                    application_date.strftime("%Y-%m-%d"),
                    status,
                    notes.strip()
                )

                st.success("Application saved successfully!")
                st.rerun()

    st.divider()

    st.subheader("Your Application Statistics")

    applications = get_applications()
    total = len(applications)

    if total > 0:

        selected_count = len(
            applications[applications["status"] == "Selected"]
        )
        interview_count = len(
            applications[applications["status"] == "Interview"]
        )
        applied_count = len(
            applications[applications["status"] == "Applied"]
        )
        rejected_count = len(
            applications[applications["status"] == "Rejected"]
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Applications", total)
        col2.metric("Applied", applied_count)
        col3.metric("Interviews", interview_count)
        col4.metric("Selected", selected_count)

        st.divider()

        st.subheader("Saved Applications")

        st.dataframe(
            applications,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("Delete an Application")

        application_ids = applications["id"].tolist()

        selected_id = st.selectbox(
            "Choose application ID",
            application_ids
        )

        if st.button("Delete Selected Application"):
            delete_application(selected_id)
            st.success("Application deleted.")
            st.rerun()

        st.divider()

        st.subheader("Download Your Applications")

        csv_data = applications.to_csv(index=False)

        st.download_button(
            "Download Applications as CSV",
            data=csv_data,
            file_name="FresherHire_Applications.csv",
            mime="text/csv"
        )

    else:
        st.info(
            "No applications saved yet. "
            "Add your first application above."
        )

# ==========================================
# 10. ABOUT PROJECT
# ==========================================

elif page == "About Project":

    st.title("ℹ️ About FresherHire AI")

    st.write("""
    FresherHire AI is a resume analysis and career preparation
    prototype designed to help freshers understand how their
    resumes compare with job descriptions.
    """)

    st.subheader("Project Features")

    features = [
        "PDF Resume Text Extraction",
        "Resume Skill Detection",
        "Job Description Skill Detection",
        "Job Match Percentage",
        "Skill Gap Analysis",
        "Interview Question Suggestions",
        "Resume Feedback",
        "Downloadable Analysis Report",
        "SQLite Job Application Tracker",
        "Application Analytics Dashboard",
        "Application Status Pie Chart",
        "Company-wise Application Bar Chart"
    ]

    for feature in features:
        st.write("✅", feature)

    st.divider()

    st.subheader("Technology Stack")

    st.write("""
    - Python
    - Streamlit
    - SQLite
    - Pandas
    - PyPDF
    """)

    st.warning(
        "The current resume analysis uses keyword matching and "
        "predefined rules. It does not yet use a connected AI model."
    )

    st.caption("FresherHire AI | Version 5.0 | Portfolio Project")
