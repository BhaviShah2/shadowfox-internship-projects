import streamlit as st

st.set_page_config(
    page_title="ML Internship Projects",
    page_icon="🚀",
    layout="wide"
)

# ---- Custom CSS ----
st.markdown("""
<style>
    /* Overall background gradient */
    .stApp {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
    }

    /* Hero title */
    .hero-title {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(90deg, #f5576c, #f093fb, #4facfe);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.2rem;
    }

    .hero-subtitle {
        font-size: 1.1rem;
        color: #b8b8d1;
        margin-bottom: 2.5rem;
    }

    /* Project cards */
    .project-card {
        background: rgba(255, 255, 255, 0.06);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 18px;
        padding: 28px 24px;
        height: 100%;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        backdrop-filter: blur(10px);
    }

    .project-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 12px 30px rgba(0, 0, 0, 0.4);
        border: 1px solid rgba(255, 255, 255, 0.25);
    }

    .card-icon {
        font-size: 2.8rem;
        margin-bottom: 10px;
        display: block;
    }

    .card-title {
        font-size: 1.35rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 8px;
    }

    .card-desc {
        color: #c3c3d9;
        font-size: 0.95rem;
        line-height: 1.5;
        margin-bottom: 16px;
        min-height: 70px;
    }

    .card-tag {
        display: inline-block;
        background: rgba(255, 255, 255, 0.1);
        color: #e0e0f0;
        font-size: 0.75rem;
        padding: 3px 10px;
        border-radius: 20px;
        margin-right: 6px;
        margin-bottom: 4px;
    }

    /* Card-specific accent colors */
    .card-boston { border-top: 4px solid #f5576c; }
    .card-loan { border-top: 4px solid #4facfe; }
    .card-pdf { border-top: 4px solid #43e97b; }

    /* Footer */
    .footer-text {
        text-align: center;
        color: #7a7a95;
        font-size: 0.85rem;
        margin-top: 3rem;
        padding-top: 1.5rem;
        border-top: 1px solid rgba(255,255,255,0.08);
    }

    /* Hide default streamlit page_link underline look, make buttons nicer */
    div[data-testid="stPageLink"] {
        background: rgba(255,255,255,0.08);
        border-radius: 10px;
        padding: 4px 10px;
    }
</style>
""", unsafe_allow_html=True)

# ---- Hero Section ----
st.markdown('<div class="hero-title">🚀 ML Internship Projects</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-subtitle">Three AI/ML projects built during the internship — '
    'pick one below or use the sidebar to navigate.</div>',
    unsafe_allow_html=True
)

# ---- Project Cards ----
col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    st.markdown("""
    <div class="project-card card-boston">
        <span class="card-icon">🏠</span>
        <div class="card-title">Boston House Prediction</div>
        <div class="card-desc">
            Predicts house prices using an XGBoost regression model trained on
            features like crime rate, rooms, and location.
        </div>
        <span class="card-tag">XGBoost</span>
        <span class="card-tag">Regression</span>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/1_Boston_House_Prediction.py", label="Open Boston Predictor →", icon="🏠")

with col2:
    st.markdown("""
    <div class="project-card card-loan">
        <span class="card-icon">💰</span>
        <div class="card-title">Loan Prediction</div>
        <div class="card-desc">
            Predicts loan approval status using a Random Forest classifier
            trained on applicant income, credit history, and more.
        </div>
        <span class="card-tag">Random Forest</span>
        <span class="card-tag">Classification</span>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/2_Loan_Prediction.py", label="Open Loan Predictor →", icon="💰")

with col3:
    st.markdown("""
    <div class="project-card card-pdf">
        <span class="card-icon">📄</span>
        <div class="card-title">PDF Chatbot</div>
        <div class="card-desc">
            Upload any PDF and chat with it using a Retrieval-Augmented
            Generation pipeline powered by LangChain, FAISS, and Groq.
        </div>
        <span class="card-tag">LangChain</span>
        <span class="card-tag">RAG</span>
        <span class="card-tag">Groq LLM</span>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/3_PDF_Chatbot.py", label="Open PDF Chatbot →", icon="📄")

# ---- Footer ----
st.markdown(
    '<div class="footer-text">Built with Streamlit • scikit-learn • XGBoost • '
    'LangChain • Groq • Hugging Face</div>',
    unsafe_allow_html=True
)