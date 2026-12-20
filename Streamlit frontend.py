

import streamlit as st
from Generator import generate_readme

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="README Auto Generator",
    page_icon="📘",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
    .stApp {
        background-color: #0e1117;
    }

    .main-title {
        font-size: 38px;
        font-weight: 800;
        color: #ffffff;
        margin-bottom: 5px;
    }

    .subtitle {
        color: #aab4c3;
        font-size: 16px;
        margin-bottom: 25px;
    }

    .section-heading {
        font-size: 21px;
        font-weight: 700;
        color: #e5e7eb;
        margin-top: 15px;
        margin-bottom: 10px;
    }

    .stButton button {
        background-color: #2563eb;
        color: white;
        border-radius: 8px;
        border: none;
        font-weight: 600;
        padding: 10px 20px;
    }

    .stDownloadButton button {
        background-color: #16a34a;
        color: white;
        border-radius: 8px;
        border: none;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:
    st.title("📘 README Generator")
    st.caption("Your documentation assistant")
    st.divider()

    st.subheader("Navigation")
    st.info("📝 README Builder")

    st.markdown("""
    **Project tools**

    - Project information
    - Technology stack
    - Features
    - Installation
    - Usage
    - License
    """)

    st.divider()
    st.caption("Version 1.0 | Portfolio Project")


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="main-title">README Auto Generator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Create professional GitHub README files without writing Markdown manually.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# PROJECT INPUT FORM
# ==========================================

with st.form("readme_form"):

    st.markdown(
        '<div class="section-heading">📌 Project Information</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        project_name = st.text_input(
            "Project Name *",
            placeholder="Example: Student Management System"
        )

        author = st.text_input(
            "Author Name",
            placeholder="Enter your name"
        )

    with col2:
        github_url = st.text_input(
            "GitHub Repository URL",
            placeholder="https://github.com/username/project"
        )

        project_version = st.text_input(
            "Project Version",
            value="1.0.0"
        )

    description = st.text_area(
        "Project Description *",
        placeholder="Explain what your project does...",
        height=100
    )

    st.divider()

    # TECHNOLOGY STACK

    st.markdown(
        '<div class="section-heading">⚙️ Technology Stack</div>',
        unsafe_allow_html=True
    )

    col3, col4 = st.columns(2)

    with col3:
        language = st.selectbox(
            "Programming Language",
            [
                "Python", "Java", "JavaScript",
                "TypeScript", "C", "C++", "C#", "Other"
            ]
        )

        framework = st.multiselect(
            "Frameworks and Libraries",
            [
                "Streamlit", "Flask", "Django",
                "React", "Node.js", "Express",
                "Bootstrap", "Tailwind CSS"
            ]
        )

    with col4:
        database = st.multiselect(
            "Database",
            [
                "MySQL", "PostgreSQL", "MongoDB",
                "SQLite", "Firebase", "None"
            ]
        )

        tools = st.multiselect(
            "Development Tools",
            [
                "Git", "GitHub", "VS Code",
                "Docker", "Postman"
            ]
        )

    st.divider()

    # FEATURES

    st.markdown(
        '<div class="section-heading">✨ Project Features</div>',
        unsafe_allow_html=True
    )

    features = st.text_area(
        "Enter project features (one feature per line)",
        placeholder="""User authentication
Dashboard
Add and update records
Delete records
Search functionality""",
        height=130
    )

    st.divider()

    # INSTALLATION

    st.markdown(
        '<div class="section-heading">📦 Installation Instructions</div>',
        unsafe_allow_html=True
    )

    installation = st.text_area(
        "Installation steps",
        placeholder="""git clone https://github.com/username/project.git
cd project
pip install -r requirements.txt""",
        height=120
    )

    st.divider()

    # USAGE

    st.markdown(
        '<div class="section-heading">🚀 Usage Instructions</div>',
        unsafe_allow_html=True
    )

    usage = st.text_area(
        "How to use your project",
        placeholder="python app.py",
        height=100
    )

    st.divider()

    # ADDITIONAL INFORMATION

    st.markdown(
        '<div class="section-heading">📄 Additional Information</div>',
        unsafe_allow_html=True
    )

    col5, col6 = st.columns(2)

    with col5:
        license_type = st.selectbox(
            "License",
            [
                "MIT", "Apache 2.0", "GPL 3.0",
                "BSD 3-Clause", "None"
            ]
        )

    with col6:
        include_author = st.checkbox(
            "Include author information",
            value=True
        )

    st.divider()

    generate = st.form_submit_button(
        "✨ Generate README",
        use_container_width=True
    )


# ==========================================
# SAVE FORM DATA
# ==========================================

if generate:

    if not project_name.strip() or not description.strip():

        st.error(
            "Please enter both Project Name and Project Description."
        )

    else:

        st.session_state["project_data"] = {
            "project_name": project_name,
            "description": description,
            "author": author,
            "github_url": github_url,
            "version": project_version,
            "language": language,
            "framework": framework,
            "database": database,
            "tools": tools,
            "features": features,
            "installation": installation,
            "usage": usage,
            "license": license_type,
            "include_author": include_author
        }

        st.success("Project information submitted successfully!")


# ==========================================
# README GENERATION AND OUTPUT
# ==========================================

if "project_data" in st.session_state:

    data = st.session_state["project_data"]

    readme_content = generate_readme(data)

    st.divider()

    st.subheader("🎉 Your README is Ready!")

    preview_tab, source_tab = st.tabs([
        "📖 Preview",
        "💻 Markdown Source"
    ])

    with preview_tab:
        st.markdown(readme_content)

    with source_tab:
        st.code(readme_content, language="markdown")

    st.download_button(
        label="⬇️ Download README.md",
        data=readme_content,
        file_name="README.md",
        mime="text/markdown",
        use_container_width=True
    )

else:
    st.info("Enter project details and click Generate README.")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Built with Python and Streamlit | README Auto Generator"
)
