import streamlit as st

st.set_page_config(
    page_title="April Ann | About Me",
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
        --accent-blue: #93c5fd;
        --dark-blue: #1e3a8a;
        --bg-primary: #0f172a;
        --bg-secondary: #1e293b;
        --bg-gradient: linear-gradient(135deg, #0f172a 0%, #1e293b 40%, #334155 100%);
        --glass-bg: rgba(15, 23, 42, 0.97);
        --glass-card: rgba(30, 41, 59, 0.92);
        --text-primary: #f8fafc;
        --text-secondary: #cbd5e1;
        --text-accent: #e2e8f0;
        --border-glow: rgba(59, 130, 246, 0.4);
        --border-light: rgba(59, 130, 246, 0.25);
    }

    .stApp {
        background: var(--bg-gradient);
        color: var(--text-primary);
        font-family: 'Inter', sans-serif;
    }

    .main-header {
        font-family: 'Inter', sans-serif;
        font-size: clamp(3rem, 7vw, 5.2rem);
        font-weight: 800;
        letter-spacing: -0.04em;
        background: linear-gradient(135deg, #3b82f6 0%, #60a5fa 40%, #93c5fd 70%, #bfdbfe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0 0 2rem 0;
        text-align: center;
        position: relative;
        text-shadow: 0 12px 40px rgba(59, 130, 246, 0.5);
    }

    .main-header::after {
        content: '';
        position: absolute;
        bottom: -10px;
        left: 50%;
        transform: translateX(-50%);
        width: 120px;
        height: 4px;
        background: linear-gradient(90deg, transparent, var(--light-blue), transparent);
        border-radius: 2px;
    }

    .stats-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1.5rem;
        margin: 3rem 0;
    }

    .stat-card {
        background: var(--glass-card);
        backdrop-filter: blur(20px);
        border: 1px solid var(--border-glow);
        border-radius: 24px;
        padding: 2.5rem 2rem;
        text-align: center;
        transition: all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94);
        position: relative;
        overflow: hidden;
    }

    .stat-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: linear-gradient(90deg, transparent, var(--light-blue), transparent);
    }

    .stat-card:hover {
        transform: translateY(-12px) scale(1.02);
        box-shadow: 
            0 40px 80px -20px rgba(59, 130, 246, 0.4),
            0 0 0 1px var(--light-blue);
        background: rgba(59, 130, 246, 0.1);
    }

    .stat-icon {
        font-size: 3rem;
        background: linear-gradient(135deg, var(--light-blue), var(--accent-blue));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 1rem;
        display: block;
    }

    .stat-number {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, var(--light-blue), var(--accent-blue));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0 0 0.5rem 0;
        line-height: 1;
    }

    .stat-label {
        color: var(--text-secondary);
        font-size: 1rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin: 0;
    }

    .content-card {
        border: 1px solid var(--border-glow);
        border-radius: 32px;
        padding: 4rem;
        line-height: 1.9;
        font-size: 1.25rem;
        font-weight: 400;
        position: relative;
        max-width: 900px;
        margin: 0 auto;
    }

    .content-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: linear-gradient(90deg, transparent, var(--light-blue), var(--accent-blue), transparent);
        border-radius: 1px;
    }

    .content-card:hover {
        transform: translateY(-8px);
        box-shadow: 
            0 60px 120px -30px rgba(59, 130, 246, 0.4),
            0 0 0 1px var(--light-blue);
        border-color: var(--light-blue);
    }

    .content-card b, .content-card strong {
        color: var(--text-primary);
        font-weight: 700;
        background: linear-gradient(135deg, var(--light-blue), var(--accent-blue));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .stDivider {
        height: 3px !important;
        background: linear-gradient(90deg, transparent 0%, var(--light-blue) 30%, var(--accent-blue) 70%, transparent 100%) !important;
        margin: 4rem auto !important;
        width: 200px !important;
        border-radius: 2px !important;
   }
    @media (max-width: 768px) {
        .content-card {
            padding: 2.5rem 2rem;
            margin: 1rem;
            font-size: 1.1rem;
        }
        
        .stats-grid {
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 1rem;
        }
        
        .main-header {
            font-size: 2.6rem;
            text-align: center;
        }
        
        .stDivider {
            width: 150px !important;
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

st.markdown('<h1 class="main-header">About Me</h1>', unsafe_allow_html=True)

st.divider()

st.markdown("""
<div class="content-card">
    My name is <b>April Ann Delos Reyes</b>. I am a hardworking and motivated student 
    who enjoys exploring new technologies and improving my programming skills. 
    I am currently a <b>Bachelor of Science in Computer Science</b> student at <b>DEBESMSCAT</b>.
</div>
""", unsafe_allow_html=True)

st.divider()