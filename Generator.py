
"""
README Generator Engine

This module converts project information into
a professional GitHub README.md document.
"""


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def clean_text(value):
    """Convert values into clean strings."""
    if value is None:
        return ""

    return str(value).strip()


def get_lines(value):
    """Convert multiline text into a list of non-empty lines."""
    if not value:
        return []

    return [
        line.strip().lstrip("-•* ").strip()
        for line in str(value).splitlines()
        if line.strip()
    ]


def create_bullet_list(items):
    """Create Markdown bullet points."""
    if not items:
        return ""

    return "\n".join(f"- {item}" for item in items)


def create_code_block(content, language="bash"):
    """Create a fenced code block safely."""

    content = clean_text(content)

    if not content:
        return ""

    # Use a longer fence if the content already contains backticks.
    longest = max(
        (len(part) for part in content.split("`")),
        default=0
    )

    fence = "`" * max(3, longest + 1)

    return f"{fence}{language}\n{content}\n{fence}"


# ==========================================
# MAIN README GENERATOR
# ==========================================

def generate_readme(data):
    """
    Generate a complete README document.

    Parameters:
        data (dict): Project information from Streamlit.

    Returns:
        str: Generated Markdown README content.
    """

    project_name = clean_text(data.get("project_name"))
    description = clean_text(data.get("description"))
    author = clean_text(data.get("author"))
    github_url = clean_text(data.get("github_url"))
    version = clean_text(data.get("version")) or "1.0.0"

    language = clean_text(data.get("language"))

    frameworks = data.get("framework", [])
    databases = data.get("database", [])
    tools = data.get("tools", [])

    features = get_lines(data.get("features"))
    installation = clean_text(data.get("installation"))
    usage = clean_text(data.get("usage"))

    license_type = clean_text(data.get("license"))
    include_author = data.get("include_author", True)

    # ======================================
    # DOCUMENT HEADER
    # ======================================

    readme = [
        f"# {project_name}",
        "",
        description,
        "",
        f"![Version](https://img.shields.io/badge/version-{version}-blue)",
        "![Documentation](https://img.shields.io/badge/documentation-README-green)",
    ]

    if license_type and license_type != "None":
        readme.append(
            f"![License](https://img.shields.io/badge/license-{license_type.replace(' ', '%20')}-orange)"
        )

    readme.extend([
        "",
        "---",
        "",
        "## 📑 Table of Contents",
        "",
        "- [About the Project](#about-the-project)",
        "- [Technologies Used](#technologies-used)",
        "- [Features](#features)",
        "- [Installation](#installation)",
        "- [Usage](#usage)",
    ])

    if include_author and author:
        readme.append("- [Author](#author)")

    if github_url:
        readme.append("- [Repository](#repository)")

    if license_type and license_type != "None":
        readme.append("- [License](#license)")

    # ======================================
    # ABOUT PROJECT
    # ======================================

    readme.extend([
        "",
        "---",
        "",
        "## 📌 About the Project",
        "",
        description,
        "",
        f"**Project Version:** {version}",
    ])

    # ======================================
    # TECHNOLOGIES
    # ======================================

    technologies = []

    if language:
        technologies.append(f"**Programming Language:** {language}")

    if frameworks:
        technologies.append(
            f"**Frameworks and Libraries:** {', '.join(frameworks)}"
        )

    if databases:
        technologies.append(
            f"**Database:** {', '.join(databases)}"
        )

    if tools:
        technologies.append(
            f"**Development Tools:** {', '.join(tools)}"
        )

    if technologies:
        readme.extend([
            "",
            "---",
            "",
            "## 🛠️ Technologies Used",
            "",
            *[f"- {tech}" for tech in technologies]
        ])

    # ======================================
    # FEATURES
    # ======================================

    if features:
        readme.extend([
            "",
            "---",
            "",
            "## ✨ Features",
            "",
            create_bullet_list(features)
        ])

    # ======================================
    # INSTALLATION
    # ======================================

    if installation:
        readme.extend([
            "",
            "---",
            "",
            "## 📦 Installation",
            "",
            "Follow these steps to install the project:",
            "",
            create_code_block(installation, "bash")
        ])

    # ======================================
    # USAGE
    # ======================================

    if usage:
        readme.extend([
            "",
            "---",
            "",
            "## 🚀 Usage",
            "",
            "Run the following commands to use the project:",
            "",
            create_code_block(usage, "bash")
        ])

    # ======================================
    # AUTHOR
    # ======================================

    if include_author and author:
        readme.extend([
            "",
            "---",
            "",
            "## 👨‍💻 Author",
            "",
            f"**{author}**"
        ])

    # ======================================
    # GITHUB REPOSITORY
    # ======================================

    if github_url:
        readme.extend([
            "",
            "---",
            "",
            "## 🔗 Repository",
            "",
            f"[View Project on GitHub]({github_url})"
        ])

    # ======================================
    # LICENSE
    # ======================================

    if license_type and license_type != "None":
        readme.extend([
            "",
            "---",
            "",
            "## 📄 License",
            "",
            f"This project is licensed under the {license_type} License."
        ])

    # ======================================
    # FOOTER
    # ======================================

    readme.extend([
        "",
        "---",
        "",
        "⭐ If you find this project useful, consider giving it a star!",
        "",
        "Generated using README Auto Generator."
    ])

    # Return the final Markdown document.
    return "\n".join(readme) + "\n"
