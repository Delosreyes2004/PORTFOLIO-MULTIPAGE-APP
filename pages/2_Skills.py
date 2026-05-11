import streamlit as st

st.set_page_config(page_title="Skills | April Ann", page_icon="🛠️")

st.markdown("""
    <style>
    @import url('https://fonts.googl
    :root {
        --bg-primary: #0f172a;
        --bg-secondary: #1e293b;
        --glass-bg: rgba(15, 23, 42, 0.95);
        --text-primary: #f8fafc;
        --text-secondary: #cbd5e1;
        --text-accent: #e2e8f0;
        --light-blue: #60a5fa;
        --border-light: rgba(59, 130, 246, 0.3);
        --progress-bg: rgba(59, 130, 246, 0.3);
        --progress-fill: #3b82f6;
    }

    .stApp {
        background: linear-gradient(135deg, var(--bg-primary) 0%, var(--bg-secondary) 100%);
        color: var(--text-primary);
        font-family: 'Inter', sans-serif;
    }

    h1 {
        color: var(--light-blue) !important;
        font-weight: 700;
        font-size: 3.2rem;
        text-align: center;
        margin-bottom: 1rem;
    }

    h2 {
        color: var(--text-primary) !important;
        font-weight: 600;
        font-size: 2rem;
    }

    .stMarkdown {
        color: var(--text-accent) !important;
        font-size: 1.2rem;
        line-height: 1.8;
    }

    .stMarkdown strong, .stMarkdown b {
        color: var(--text-primary) !important;
    }

    .stProgress > div > div > div > div {
        background-color: var(--progress-fill) !important;
    }

    .stProgress {
        background-color: var(--progress-bg) !important;
    }

    .stButton > button {
        background: linear-gradient(135deg, var(--light-blue), #3b82f6) !important;
        color: var(--text-primary) !important;
        border: none !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        padding: 1rem 1.5rem !important;
        transition: none !important;
        box-shadow: 0 8px 25px rgba(59, 130, 246, 0.3) !important;
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #3b82f6, var(--light-blue)) !important;
        box-shadow: 0 12px 35px rgba(59, 130, 246, 0.4) !important;
    }

    .stDivider {
        height: 2px !important;
        background: linear-gradient(90deg, transparent, var(--light-blue), transparent) !important;
        margin: 3rem auto !important;
        width: 250px !important;
    }

    .stCaption {
        color: var(--text-secondary) !important;
        font-size: 0.9rem !important;
    }
    [data-testid="stSidebar"] {
        background: #08122b;
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

            
    </style>
    """, unsafe_allow_html=True)

st.title("My Technical Skills")
st.write("---")

st.write("""
I am dedicated to continuous improvement and stay curious about the ever-evolving 
tech landscape. Here is a look at my current expertise and the tools I am mastering.
""")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Programming & Logic")
    
    st.write("Python Programming")
    st.progress(75)
    st.caption("Passionate about creating logic-driven applications and automation.")

    st.write("Web Development (Streamlit)")
    st.progress(65)
    st.caption("Building interactive, data-driven web apps with Python.")

with col2:
    st.subheader("Creative & Design")
    
    st.write("UI/UX Design")
    st.progress(70)
    st.caption("Designing clean, user-friendly layouts for web applications.")
    
    st.write("Graphic Design")
    st.progress(80)
    st.caption("Experience in creating visual content.")

st.divider()

st.header("Tools & Technologies")

badge_col1, badge_col2, badge_col3, badge_col4 = st.columns(4)

with badge_col1:
    st.button("🐍 Python", use_container_width=True)
with badge_col2:
    st.button("📁 GitHub", use_container_width=True)
with badge_col3:
    st.button("🖼️ Canva/PS", use_container_width=True)
with badge_col4:
    st.button("🚀 Streamlit", use_container_width=True)