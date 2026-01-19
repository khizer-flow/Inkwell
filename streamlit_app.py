import streamlit as st
import yaml
from yaml.loader import SafeLoader
import streamlit_authenticator as stauth
from app.db.storage import init_db
from app.utils.navigation import navbar

# Initialize database
init_db()

st.set_page_config(
    page_title="AI-Powered Script & Story Generator",
    layout="wide",
)

with open('config.yaml') as file:
    config = yaml.load(file, Loader=SafeLoader)

authenticator = stauth.Authenticate(
    config['credentials'],
    config['cookie']['name'],
    config['cookie']['key'],
    config['cookie']['expiry_days']
)

authenticator.login()

if st.session_state["authentication_status"]:
    # If logged in, we can either show the Home page content here OR
    # redirect to the dedicated Home page. 
    # Since navbar uses st.switch_page, it's safer to have a landing here that automatically redirects
    # or just replicates the navbar and home content.
    # For a clean architecture, let's redirect to 'pages/1_🏠_Home.py' immediately,
    # OR lets render the navbar and the Home content directly here if this is the "main" entry.
    # However, st.switch_page might be annoying if it runs on every reload.
    
    # Better approach: Render the Sidebar logout here (since navbar hides sidebar nav but we might want logout access)
    # OR put logout in the navbar? st-option-menu doesn't support generic buttons easily.
    # Let's keep the sidebar for "Logout" for now as per original code.
    
    authenticator.logout("Logout", "sidebar")
    
    # Hide default sidebar nav (handled in navbar() but good to enforce here too)
    st.markdown("""
        <style>
            [data-testid="stSidebarNav"] {display: none;}
        </style>
    """, unsafe_allow_html=True)
    
    # Switch to the new Home page to ensure consistent UI
    st.switch_page("pages/1_🏠_Home.py")

elif st.session_state["authentication_status"] is False:
    st.error('Username/password is incorrect')
elif st.session_state["authentication_status"] is None:
    st.warning('Please enter your username and password')

