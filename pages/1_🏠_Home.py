import streamlit as st
from app.utils.navigation import navbar

st.set_page_config(page_title="Home - AI Studio", layout="wide")

# Navbar
navbar(current_page="Home")

# Hero Section
st.markdown("""
<div style="text-align: center; padding: 5rem 0 4rem 0;">
    <h1 style="
        font-size: 4rem; 
        font-weight: 800;
        background: linear-gradient(135deg, #FFFFFF 0%, #A0A0A0 50%, #7D3C98 100%); 
        -webkit-background-clip: text; 
        -webkit-text-fill-color: transparent;
        line-height: 1.2;
        margin-bottom: 1.5rem;
    ">
        Unleash Your Imagination
    </h1>
    <p style="
        font-size: 1.3rem; 
        color: #b0b0b0; 
        max-width: 600px; 
        margin: 0 auto 2.5rem auto;
        line-height: 1.6;
    ">
        Craft compelling scripts, track emerging trends, and organize your creative universe—all powered by AI.
    </p>
    <div>
        <a href="Studio" target="_self" style="text-decoration: none;">
            <button style="
                background: linear-gradient(90deg, #7D3C98 0%, #00E5FF 100%);
                color: white;
                border: none;
                padding: 1rem 2.5rem;
                font-size: 1.1rem;
                border-radius: 50px;
                font-weight: 700;
                cursor: pointer;
                box-shadow: 0 10px 30px rgba(125, 60, 152, 0.4);
                transition: transform 0.2s, box-shadow 0.2s;
            ">
                🚀 Start Creating
            </button>
        </a>
    </div>
</div>
""", unsafe_allow_html=True)

# Feature Grid
st.markdown("<h3 style='text-align: center; margin-bottom: 2rem; color: #fff; font-weight: 600; font-size: 1.8rem;'>Why Choose AI Studio?</h3>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3, gap="medium")

def feature_card(emoji, title, description, color):
    return f"""
    <div class="glass-card" style="
        height: 320px; 
        display: flex; 
        flex-direction: column; 
        justify-content: flex-start;
        align-items: center; 
        text-align: center; 
        padding: 2rem;
        border: 1px solid rgba(255, 255, 255, 0.08);
    ">
        <div style="
            font-size: 3rem; 
            margin-bottom: 1.5rem; 
            background: rgba(255,255,255,0.05); 
            width: 80px; 
            height: 80px; 
            line-height: 80px; 
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
        ">{emoji}</div>
        <h3 style="color: {color}; font-size: 1.4rem; margin-bottom: 1rem; font-weight: 600; min-height: 3rem; display: flex; align-items: center;">{title}</h3>
        <p style="color: #a0a0a0; font-size: 0.95rem; line-height: 1.6; margin: 0; flex-grow: 1;">{description}</p>
    </div>
    """

with col1:
    st.markdown(feature_card("✨", "AI Generation", "Powered by Mistral & Llama models to craft engaging stories and scripts instantly.", "#00E5FF"), unsafe_allow_html=True)

with col2:
    st.markdown(feature_card("📈", "Trend Analytics", "Analyze real-time data from IMDb and Reddit to find the next big hit.", "#7D3C98"), unsafe_allow_html=True)

with col3:
    st.markdown(feature_card("📂", "Smart Library", "Keep your generations organized, view history, and export to PDF with ease.", "#00E5FF"), unsafe_allow_html=True)
