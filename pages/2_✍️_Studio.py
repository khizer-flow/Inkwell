import time
import streamlit as st

from app.config import load_settings
from app.llm.generator import generate_content
from app.llm.suggestions import (
    suggest_characters,
    suggest_dialogues,
    suggest_scenes_and_themes,
)
from app.db.storage import save_generation
from app.utils.pdf import create_story_pdf
from app.utils.navigation import navbar

st.set_page_config(page_title="Studio - Create", layout="wide")

# Navbar
navbar(current_page="Studio")

HF_MODEL_CHOICES = [
    "mistralai/Mistral-7B-Instruct-v0.2",
    "meta-llama/Llama-3.1-8B-Instruct",
    "meta-llama/Llama-3-8B-Instruct",
    "mistralai/Mixtral-8x7B-Instruct-v0.1",
]

def sidebar_settings() -> dict:
    # Use expander instead of sidebar for cleaner look in "Modern" mode, or keep sidebar but style it.
    # User requested top nav, but settings might still live in sidebar.
    # However, let's keep sidebar for "Configuration" as per original request, 
    # but the NAVIGATION is now top.
    
    st.sidebar.header("⚙️ Studio Settings")
    default_words = 250
    words = st.sidebar.number_input(
        "Target words (200–300 recommended)", min_value=100, max_value=1500, value=default_words, step=50
    )
    if words > 400:
        st.sidebar.warning(
            "Generating long content may exceed 5 seconds. Consider <= 300 words for speed."
        )

    st.sidebar.subheader("Model")
    model_id = st.sidebar.selectbox("Hugging Face model", HF_MODEL_CHOICES, index=0)
    temperature = st.sidebar.slider("Temperature", min_value=0.0, max_value=1.5, value=0.7, step=0.05)

    return {"target_words": words, "model_id": model_id, "temperature": temperature}


def input_form() -> dict:
    st.header("✍️ Creative Studio")
    st.caption("Craft stories or scripts with AI assistance.")
    
    st.subheader("Structured Input")
    with st.expander("Story Parameters", expanded=False):
        col1, col2, col3, col4 = st.columns([1.2, 1.2, 1.2, 1.0])
        with col1:
            genre = st.selectbox(
                "Genre",
                [
                    "Fantasy",
                    "Sci-Fi",
                    "Drama",
                    "Thriller",
                    "Romance",
                    "Comedy",
                    "Horror",
                    "Action",
                ],
                index=0,
            )
        with col2:
            theme = st.selectbox(
                "Theme",
                [
                    "Friendship",
                    "Betrayal",
                    "Redemption",
                    "Survival",
                    "Identity",
                    "Courage",
                    "Justice",
                ],
                index=0,
            )
        with col3:
            tone = st.selectbox(
                "Tone",
                [
                    "Light",
                    "Dark",
                    "Humorous",
                    "Serious",
                    "Hopeful",
                    "Gritty",
                ],
                index=0,
            )
        with col4:
            content_type = st.selectbox("Content Type", ["Story", "Script"], index=0)

    prompt_notes = st.text_area(
        "Optional notes (setting, character names, constraints)",
        placeholder="e.g., near-future city, detective with a secret, twist ending",
        height=150,
    )

    return {
        "genre": genre,
        "theme": theme,
        "tone": tone,
        "content_type": content_type,
        "notes": prompt_notes,
    }


def generation_section(user_inputs: dict, settings: dict) -> None:
    st.subheader("Generation")
    col_a, col_b = st.columns([1, 1])
    with col_a:
        generate_clicked = st.button("Generate Content", type="primary")
    with col_b:
        regen_part = st.text_input(
            "Regenerate a specific part (optional)", value=""
        )

    if generate_clicked:
        start = time.time()
        with st.spinner("AI is brainstorming..."):
            content = generate_content(
                genre=user_inputs["genre"],
                theme=user_inputs["theme"],
                tone=user_inputs["tone"],
                content_type=user_inputs["content_type"],
                additional_notes=user_inputs["notes"],
                target_words=settings["target_words"],
                specific_edit=regen_part or None,
                model_id=settings.get("model_id"),
                temperature=settings.get("temperature", 0.7),
            )
            duration = time.time() - start
        st.success(f"Generated in {duration:.2f}s")
        
        save_generation(
            genre=user_inputs["genre"],
            theme=user_inputs["theme"],
            tone=user_inputs["tone"],
            content_type=user_inputs["content_type"],
            content=content,
            words=settings["target_words"],
        )

        st.markdown("### Generated Result")
        st.code(content, language="markdown")
        
        # PDF Download Button
        pdf_data = create_story_pdf(
            title=f"{user_inputs['genre']} {user_inputs['content_type']}",
            genre=user_inputs["genre"],
            content=content
        )
        st.download_button(
            label="📄 Download as PDF",
            data=pdf_data,
            file_name=f"story_{int(time.time())}.pdf",
            mime="application/pdf"
        )


def suggestion_section(user_inputs: dict) -> None:
    st.divider()
    st.subheader("✨ AI Suggestions")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Suggest Characters"):
            with st.spinner("Suggesting characters..."):
                txt = suggest_characters(user_inputs["genre"], user_inputs["theme"], user_inputs["tone"])
            st.info("Character Ideas")
            st.code(txt)
        if st.button("Suggest Dialogues"):
            with st.spinner("Suggesting dialogues..."):
                txt = suggest_dialogues(user_inputs["genre"], user_inputs["theme"], user_inputs["tone"])
            st.info("Dialogue Snippets")
            st.code(txt)
    with col2:
        if st.button("Suggest Scenes & Themes"):
            with st.spinner("Suggesting scenes & themes..."):
                txt = suggest_scenes_and_themes(user_inputs["genre"], user_inputs["theme"], user_inputs["tone"])
            st.info("Scene Concepts")
            st.code(txt)


if __name__ == "__main__":
    load_settings()
    settings = sidebar_settings()
    inputs = input_form()
    generation_section(inputs, settings)
    suggestion_section(inputs)
