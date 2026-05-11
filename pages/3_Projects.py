import streamlit as st

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    :root {
        --bg-primary: #0f172a;
        --bg-secondary: #1e293b;
        --glass-bg: rgba(15, 23, 42, 0.95);
        --text-primary: #f8fafc;
        --text-secondary: #cbd5e1;
        --text-accent: #e2e8f0;
        --light-blue: #60a5fa;
        --border-light: rgba(59, 130, 246, 0.3);
        --button-blue: linear-gradient(135deg, #3b82f6, #60a5fa);
    }

    .stApp {
        background: linear-gradient(135deg, var(--bg-primary) 0%, var(--bg-secondary) 100%);
        color: var(--text-primary);
        font-family: 'Inter', sans-serif;
    }

    h1 {
        color: var(--light-blue) !important;
        font-weight: 700;
        font-size: 3.5rem;
        text-align: center;
        margin-bottom: 1.5rem;
    }

    h2 {
        color: var(--text-primary) !important;
        font-weight: 600;
        font-size: 2.2rem;
    }

    .stMarkdown {
        color: var(--text-accent) !important;
        font-size: 1.25rem;
        line-height: 1.8;
    }

    .stMarkdown strong, .stMarkdown b {
        color: var(--text-primary) !important;
    }

    .project-btn {
        background: var(--button-blue) !important;
        border: none !important;
        color: var(--text-primary) !important;
        padding: 1.2rem 2.5rem !important;
        border-radius: 20px !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        box-shadow: 0 10px 30px rgba(59, 130, 246, 0.4) !important;
        display: block !important;
        margin: 2rem auto !important;
        text-decoration: none !important;
        text-align: center !important;
        max-width: 300px !important;
    }

    .project-btn:hover {
        box-shadow: 0 15px 40px rgba(59, 130, 246, 0.5) !important;
        transform: translateY(-2px) !important;
    }

    .stDivider {
        height: 2px !important;
        background: linear-gradient(90deg, transparent, var(--light-blue), transparent) !important;
        margin: 3rem auto !important;
        width: 250px !important;
    }
    [data-testid="stSidebar"] {
        background: #08122b;
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

    </style>
    """, unsafe_allow_html=True)

st.title("My Projects")
st.write("---")

with st.container():
    st.subheader("Student Portfolio Website")
    st.write("""
    A simple multipage portfolio website created using **Streamlit** that 
    displays personal information, skills, and projects.
    """)

    url = "https://delosreyes2004.github.io/delosreyes_portfolio/"

    st.markdown(f'''
        <a href="{url}" target="_blank" class="project-btn">
            View My Website (GitHub)
        </a>
    ''', unsafe_allow_html=True)