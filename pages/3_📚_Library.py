import pandas as pd
import streamlit as st
from app.db.storage import get_all_generations
from app.utils.pdf import create_story_pdf
from app.utils.navigation import navbar

st.set_page_config(page_title="Library - History", layout="wide")

# Navbar
navbar(current_page="Library")

def display_library() -> None:
    st.header("📚 Library")
    st.caption("Review your past creations.")
    
    generations = get_all_generations()
    
    if not generations:
        st.info("No content generated yet. Go to the Studio to start writing!")
        return

    # Create DataFrame for overview
    df = pd.DataFrame(generations)
    
    # Show overview table (hide full content)
    st.dataframe(
        df[["id", "created_at", "genre", "theme", "tone", "content_type", "words"]],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Detail View Selection
    st.subheader("📖 Read Story")
    story_ids = df["id"].tolist()
    # Sort IDs descending for convenience
    story_ids.sort(reverse=True)
    
    selected_id = st.selectbox("Select Story ID to read:", story_ids)
    
    if selected_id:
        # Find the selected row
        row = df[df["id"] == selected_id].iloc[0]
        
        st.markdown(f"### {row['genre']} - {row['theme']}")
        st.caption(f"**ID:** {row['id']} | **Created:** {row['created_at']} | **Type:** {row['content_type']} | **Tone:** {row['tone']}")
        
        # PDF Download Button
        pdf_data = create_story_pdf(
            title=f"{row['genre']} {row['content_type']} - {row['theme']}",
            genre=row["genre"],
            content=row['content']
        )
        st.download_button(
            label="📄 Download as PDF",
            data=pdf_data,
            file_name=f"story_{row['id']}.pdf",
            mime="application/pdf"
        )

        with st.container(border=True):
            st.markdown(row['content'])

if __name__ == "__main__":
    display_library()
