import os
import streamlit as st

st.set_page_config(page_title="My Portfolio", page_icon="💼", layout="wide")

# ---------- EDIT YOUR DETAILS HERE ----------
NAME = "Your Name"
TITLE = "BS Computer Science Student"
ABOUT = (
    "I build web apps and AI projects. "
    "I'm interested in information security, NLP, and GenAI."
)
EMAIL = "your.email@example.com"
LINKEDIN = "https://linkedin.com/in/yourprofile"
GITHUB = "https://github.com/yourusername"

PROJECTS = [
    {
        "name": "Smart Estate Platform",
        "desc": "Real estate backend with property listings, image uploads and user login.",
        "tech": "Node.js, Express, MongoDB, Cloudinary, JWT",
        "link": "https://github.com/yourusername/smart-estate",
    },
    {
        "name": "PDF Question Answering App",
        "desc": "Upload a PDF and ask questions about it using RAG.",
        "tech": "Python, Streamlit, FAISS, Groq",
        "link": "https://github.com/yourusername/pdf-rag-app",
    },
]

SKILLS = {"Python": 80, "JavaScript": 70, "SQL": 65, "Machine Learning": 60}

EDUCATION = [
    ("BS Computer Science", "Your University", "2022 - Present"),
]
# --------------------------------------------

PROFILE_IMG = "assets/profile.jpg"
RESUME = "assets/resume.pdf"

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Projects", "Skills", "Education", "Contact"])

if page == "Home":
    col1, col2 = st.columns([1, 2])
    with col1:
        if os.path.exists(PROFILE_IMG):
            st.image(PROFILE_IMG, width=250)
        else:
            st.info("Add your photo at assets/profile.jpg")
    with col2:
        st.title(NAME)
        st.subheader(TITLE)
        st.write(ABOUT)
        if os.path.exists(RESUME):
            with open(RESUME, "rb") as f:
                st.download_button("📄 Download Resume", f, file_name="resume.pdf")
        else:
            st.caption("Add your resume at assets/resume.pdf to show a download button.")

elif page == "Projects":
    st.title("Projects")
    for p in PROJECTS:
        with st.container(border=True):
            st.subheader(p["name"])
            st.write(p["desc"])
            st.caption(f"Tech: {p['tech']}")
            st.link_button("View on GitHub", p["link"])

elif page == "Skills":
    st.title("Skills")
    for skill, level in SKILLS.items():
        st.write(skill)
        st.progress(level)

elif page == "Education":
    st.title("Education")
    for degree, school, years in EDUCATION:
        with st.container(border=True):
            st.subheader(degree)
            st.write(school)
            st.caption(years)

elif page == "Contact":
    st.title("Contact Me")
    st.write(f"📧 {EMAIL}")
    c1, c2 = st.columns(2)
    c1.link_button("LinkedIn", LINKEDIN)
    c2.link_button("GitHub", GITHUB)
