import streamlit as st
from streamlit_option_menu import option_menu

def navbar(current_page="Home"):
    # Inject CSS
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    # Map page dictionary
    # Options: "Home", "Studio", "Library", "Trends"
    page_map = {
        "Home": 0,
        "Studio": 1,
        "Library": 2,
        "Trends": 3
    }
    
    default_index = page_map.get(current_page, 0)
    
    # Hide default sidebar nav
    st.markdown("""
        <style>
            [data-testid="stSidebarNav"] {display: none;}
        </style>
    """, unsafe_allow_html=True)

    with st.container():
        selected = option_menu(
            menu_title=None,
            options=["Home", "Studio", "Library", "Trends"],
            icons=["house-door-fill", "stars", "collection-play-fill", "arrow-up-right-circle-fill"],
            menu_icon="cast",
            default_index=default_index,
            orientation="horizontal",
            key="main_nav_v2", # Force re-render to clear cache
            styles={
                "container": {
                    "padding": "0!important",
                    "background-color": "transparent !important"  # Force transparency so gradient shows through
                },
                "icon": {
                    "color": "#00E5FF", 
                    "font-size": "1.0rem"
                }, 
                "nav-link": {
                    "font-size": "1rem",
                    "text-align": "center",
                    "margin": "0 5px",
                    "padding": "10px 15px",
                    "color": "#e0e0e0",
                    "background-color": "transparent",
                    "border-radius": "15px",
                    "transition": "all 0.3s ease"
                },
                "nav-link-selected": {
                    "background-color": "rgba(125, 60, 152, 0.3)", # Semi-transparent Purple
                    "color": "#ffffff",
                    "border": "1px solid #7D3C98",
                    "box-shadow": "0 0 15px rgba(125, 60, 152, 0.5)",
                    "font-weight": "600"
                },
            }
        )

    # Navigation Logic
    if selected != current_page:
        if selected == "Home":
            st.switch_page("pages/1_🏠_Home.py")
        elif selected == "Studio":
            st.switch_page("pages/2_✍️_Studio.py")
        elif selected == "Library":
            st.switch_page("pages/3_📚_Library.py")
        elif selected == "Trends":
            st.switch_page("pages/4_📈_Trends.py") 
