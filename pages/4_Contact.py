import streamlit as st

st.set_page_config(
    page_title="Let's Connect",
    page_icon="💙",
    layout="wide"
)

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    :root {
        --bg-primary: #0f172a;
        --bg-secondary: #1e293b;
        --light-blue: #60a5fa;

        --text-primary: #ffffff;
        --text-secondary: #e2e8f0;

        --form-bg: rgba(30, 41, 59, 0.95);
        --border-light: rgba(255, 255, 255, 0.15);
    }

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: linear-gradient(
            135deg,
            var(--bg-primary) 0%,
            var(--bg-secondary) 100%
        );
        color: var(--text-primary);
    }

    [data-testid="stSidebar"] {
        background: #08122b;
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

    h1 {
        color: var(--light-blue) !important;
        font-weight: 800;
        font-size: 3.5rem;
        text-align: center;
        margin-bottom: 1rem;
    }

    h2, h3, h4 {
        color: #ffffff !important;
        font-weight: 700;
    }

    p, label, span, div {
        color: var(--text-secondary);
    }

    hr {
        border: none;
        height: 1px;
        background: rgba(255,255,255,0.15);
        margin: 2rem 0;
    }

    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background: var(--form-bg);
        color: #ffffff !important;
        border: 1px solid var(--border-light);
        border-radius: 12px;
        padding: 0.9rem;
    }

    .stTextInput > div > div > input::placeholder,
    .stTextArea textarea::placeholder {
        color: #cbd5e1;
    }

    .stButton > button,
    .stForm .stButton > button {
        background: #2563eb;
        color: white !important;
        border: none;
        border-radius: 12px;
        font-weight: 700;
        padding: 0.8rem 2rem;
        transition: 0.3s ease;
    }

    .stButton > button:hover,
    .stForm .stButton > button:hover {
        background: #1d4ed8;
        transform: translateY(-2px);
    }

    .stSuccess {
        background: rgba(37, 99, 235, 0.15);
        border: 1px solid rgba(96, 165, 250, 0.4);
        color: white !important;
        border-radius: 12px;
        padding: 1rem;
    }

    @media (max-width: 768px) {
        h1 {
            font-size: 2.5rem;
        }
    }
    </style>
""", unsafe_allow_html=True)

st.title("Let's Connect")
st.write("---")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Contact Information")
    st.write("👤 **Name:** April Ann Delos Reyes")
    st.write("📧 **Email:** aprilanndelosreyes0@gmail.com")

with col2:
    st.subheader("Send a Message")

    with st.form("contact_form"):
        user_name = st.text_input("Your Name")
        user_email = st.text_input("Your Email")
        message = st.text_area("Message")

        if st.form_submit_button("Send"):
            st.success("Thank you for reaching out, April Ann will get back to you soon!")