import streamlit as st

st.set_page_config(
    page_title="April Ann | Home",
    page_icon="💙",
    layout="wide"
)

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    :root {
        --primary-blue: #1e40af;
        --secondary-blue: #3b82f6;
        --light-blue: #60a5fa;
        --dark-blue: #1e3a8a;
        --bg-primary: #0f172a;
        --bg-secondary: #1e293b;
        --bg-card: rgba(30, 41, 59, 0.85);
        --text-primary: #f8fafc;
        --text-secondary: #cbd5e1;
        --text-accent: #e2e8f0;
        --border-light: rgba(59, 130, 246, 0.2);
        --glass-bg: rgba(15, 23, 42, 0.9);
    }

    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #334155 100%);
        color: var(--text-primary);
    }

    h1.main-header {
        font-family: 'Inter', sans-serif;
        font-weight: 800;
        font-size: 3.5rem;
        background: linear-gradient(135deg, #3b82f6 0%, #60a5fa 50%, #93c5fd 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 8px;
        letter-spacing: -0.02em;
        text-shadow: 0 4px 20px rgba(59, 130, 246, 0.3);
    }

    .content-card {
        background: var(--glass-bg);
        backdrop-filter: blur(20px);
        border: 1px solid var(--border-light);
        border-radius: 24px;
        padding: 2.5rem;
        box-shadow: 
            0 25px 50px -12px rgba(0, 0, 0, 0.4),
            0 0 0 1px rgba(255, 255, 255, 0.05);
        font-family: 'Inter', sans-serif;
        line-height: 1.75;
    }

    .content-card h3 {
        color: var(--light-blue);
        font-size: 1.5rem;
        font-weight: 700;
        margin: 0 0 1.5rem 0;
        letter-spacing: -0.01em;
    }

    .content-card p {
        color: var(--text-secondary);
        font-size: 1.1rem;
        font-weight: 400;
        margin: 0;
    }

    .content-card b {
        color: var(--text-primary);
        font-weight: 700;
    }

    .subtitle {
        font-family: 'Inter', sans-serif;
        font-size: 1.25rem;
        color: var(--text-accent);
        font-weight: 400;
        margin-top: -10px;
        margin-bottom: 3rem;
        letter-spacing: -0.01em;
    }

    .img-frame {
        border-radius: 28px;
        overflow: hidden;
        border: 2px solid var(--border-light);
        box-shadow: 
            0 35px 60px -15px rgba(30, 41, 59, 0.7),
            0 0 0 1px rgba(255, 255, 255, 0.1),
            inset 0 1px 0 rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease;
    }

    .img-frame:hover {
        transform: translateY(-8px);
        box-shadow: 
            0 45px 80px -20px rgba(59, 130, 246, 0.4),
            0 0 0 1px rgba(59, 130, 246, 0.3);
    }

    .sb-tag {
        color: var(--text-primary) !important;
        background: rgba(59, 130, 246, 0.2) !important;
        border: 1px solid var(--border-light) !important;
        font-size: 0.875rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        padding: 0.5rem 1rem !important;
        border-radius: 12px;
    }

    .stat-box {
        background: rgba(30, 58, 138, 0.9);
        backdrop-filter: blur(16px);
        padding: 1.5rem 2rem;
        border-radius: 20px;
        border: 1px solid var(--border-light);
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1rem;
        transition: all 0.3s ease;
    }

    .stat-box:hover {
        background: rgba(59, 130, 246, 0.15);
        border-color: var(--light-blue);
        transform: translateY(-2px);
    }

    .stat-label {
        color: var(--text-secondary) !important;
        font-size: 0.95rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    .stat-value {
        color: var(--text-primary) !important;
        font-weight: 800;
        font-size: 1.6rem;
        background: linear-gradient(135deg, var(--light-blue), #93c5fd);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .contact-title {
        color: var(--light-blue) !important;
        font-size: 1.1rem;
        font-weight: 700;
        text-transform: uppercase;
        margin-bottom: 1.5rem;
        letter-spacing: 0.08em;
        opacity: 0.95;
    }

    .contact-icons {
        font-size: 1.8rem;
        display: flex;
        justify-content: center;
        gap: 2rem;
        color: var(--light-blue) !important;
        transition: all 0.3s ease;
    }

    .contact-icons a:hover {
        color: var(--text-primary) !important;
        transform: translateY(-3px) scale(1.1);
    }

    @media (max-width: 768px) {
        h1.main-header {
            font-size: 2.5rem;
        }
        
        .content-card {
            padding: 2rem 1.5rem;
        }
        
        .subtitle {
            font-size: 1.1rem;
        }
    }
    [data-testid="stSidebar"] {
        background: #08122b;
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

    </style>
    """, unsafe_allow_html=True)

st.markdown('<h1 class="main-header">Hi! I am April Ann</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Student • Aspiring Web Developer • Creative Designer</p>', unsafe_allow_html=True)

col1, col2 = st.columns([1.6, 1], gap="large")

with col1:
    st.markdown("""
    <div class="content-card">
        <h3>Welcome to my Portfolio</h3>
        <p>I am <b>April Ann Delos Reyes</b>, a student who is passionate about learning technology web development and creative design. This website showcases my personal information skills projects and experiences using Python and Streamlit.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.image("image/april ann.png", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)