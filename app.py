import streamlit as st
from reportlab.pdfgen import canvas
import os

# --- PAGE SETUP ---
st.set_page_config(
    page_title="NoteGenie | Neon OS",
    page_icon="🔮",
    layout="wide"
)

# --- NEON CYBERPUNK CSS WITH FLICKER ANIMATION ---
st.markdown("""
    <style>
    /* 1. Animation for Neon Flicker */
    @keyframes flicker {
        0%, 18%, 22%, 25%, 53%, 57%, 100% {
            text-shadow: 0 0 10px #00F3FF, 0 0 20px #00F3FF, 0 0 40px #00F3FF;
        }
        20%, 24%, 55% {
            text-shadow: none;
            color: #003333;
        }
    }

    /* 2. Midnight Background */
    .stApp {
        background-color: #050505;
        background-image: radial-gradient(circle at 50% 50%, #0a0a0a 0%, #050505 100%);
    }

    /* 3. Sidebar - Neon Cyan Border */
    section[data-testid="stSidebar"] {
        background-color: #000000 !important;
        border-right: 2px solid #00F3FF;
    }
    
    section[data-testid="stSidebar"] .stMarkdown, 
    section[data-testid="stSidebar"] p, 
    section[data-testid="stSidebar"] label {
        color: #00F3FF !important;
        text-shadow: 0 0 5px #00F3FF;
    }

    /* 4. NEON MAGENTA BUTTONS */
    div.stButton > button {
        background-color: transparent !important;
        color: #FF00FF !important;
        border: 2px solid #FF00FF !important;
        border-radius: 4px !important;
        font-weight: 800 !important;
        text-transform: uppercase;
        box-shadow: 0 0 10px #FF00FF;
        transition: 0.3s;
        width: 100%;
    }
    
    div.stButton > button:hover {
        background-color: #FF00FF !important;
        color: #FFFFFF !important;
        box-shadow: 0 0 30px #FF00FF;
    }

    /* 5. HERO SECTION - Flicker Title */
    .hero-section {
        text-align: center;
        padding: 50px 0px;
    }

    .hero-title {
        font-size: 90px !important;
        font-weight: 900;
        color: #00F3FF !important; 
        animation: flicker 3s infinite alternate; /* The Flicker Effect */
        letter-spacing: -2px;
        margin-bottom: 0px;
    }

    .hero-subtext {
        font-size: 20px;
        color: #FFFFFF !important;
        text-shadow: 0 0 5px #00F3FF;
        opacity: 0.9;
    }

    /* 6. NEON DATA CARDS */
    div[data-testid="stVerticalBlock"] > div.stColumn > div {
        background: rgba(10, 10, 10, 0.9) !important;
        border: 1px solid #00F3FF !important;
        border-radius: 12px !important;
        padding: 25px !important;
        box-shadow: 0 0 15px rgba(0, 243, 255, 0.2);
    }

    /* 7. Heading & Text Visibility */
    h1, h2, h3 {
        color: #00F3FF !important;
        text-shadow: 0 0 5px #00F3FF;
    }

    .stMarkdown p, .stMarkdown li, .stInfo {
        color: #E0E0E0 !important;
    }

    /* Checkbox Colors */
    .stCheckbox label {
        color: #FFFFFF !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HERO ---
st.markdown("""
    <div class="hero-section">
        <h1 class="hero-title">NOTEGENIE</h1>
        <p class="hero-subtext">ORCHESTRATING AI AGENTS // AUTOMATING WORKFLOWS</p>
    </div>
""", unsafe_allow_html=True)

# --- SIDEBAR ---
st.sidebar.title("⚡ DATA_INPUT")
option = st.sidebar.radio("CHOOSE PROTOCOL", ["Audio Upload", "Text Input"])

audio_file = None
text = ""

if option == "Audio Upload":
    audio_file = st.sidebar.file_uploader("UPLOAD SOURCE", type=["mp3", "wav"])
if option == "Text Input":
    text = st.sidebar.text_area("PASTE DATA", height=200)

generate = st.sidebar.button("INITIALIZE ANALYSIS")

# --- PROCESSING ---
if generate:
    if text == "" and audio_file is None:
        st.warning("⚠️ SOURCE DATA MISSING.")
    else:
        with st.spinner("NEURAL NETWORK PROCESSING..."):
            # Simulation
            summary = "Meeting summary: Project 'Neon' is ready for deployment. Team to sync on final API keys by Friday."
            actions = ["Verify .env variables", "Test CSS flicker", "Finalize reportlab export"]

        st.success("⚡ ANALYSIS SUCCESSFUL")
        
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("📝 RAW_TRANSCRIPT")
            st.write(text if text else "Audio stream decrypted.")
        with col2:
            st.subheader("📌 DATA_SUMMARY")
            st.write(summary)

        st.divider()
        st.subheader("✅ TARGET_OBJECTIVES")
        for action in actions:
            st.checkbox(action, key=action)

        # PDF Logic
        def create_pdf(summary):
            file_name = "NoteGenie_Neon.pdf"
            c = canvas.Canvas(file_name)
            c.drawString(100, 750, f"Summary: {summary[:50]}...")
            c.save()
            return file_name

        pdf_file = create_pdf(summary)
        with open(pdf_file, "rb") as f:
            st.download_button("📥 DOWNLOAD_SYSTEM_REPORT", f, file_name="NoteGenie_Report.pdf")

# Footer
st.divider()
st.caption("⚡ NOTEGENIE OS // EST. 2026")