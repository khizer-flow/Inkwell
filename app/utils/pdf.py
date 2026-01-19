from fpdf import FPDF

def create_story_pdf(title: str, genre: str, content: str) -> bytes:
    """
    Generates a PDF for a given story.
    
    Args:
        title (str): The title/theme of the story.
        genre (str): The genre of the story.
        content (str): The main text content.
        
    Returns:
        bytes: The content of the PDF file as bytes, ready for download.
    """
    # FPDF 1.7.2 native fonts only support Latin-1. We must ensure all text passed
    # to .cell() or .multi_cell() is encoded/decoded to strip incompatible chars.
    def sanitize(text: str) -> str:
        # Normalize some common chars first
        text = text.replace("’", "'").replace("“", '"').replace("”", '"').replace("—", "-").replace("–", "-")
        # Force strict latin-1, replacing unknown with '?'
        return text.encode("latin-1", "replace").decode("latin-1")

    safe_title = sanitize(title)
    safe_genre = sanitize(genre)
    safe_content = sanitize(content)

    pdf = FPDF()
    pdf.add_page()
    
    # Title
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, safe_title, ln=True, align="C")
    
    # Genre
    pdf.set_font("Arial", "I", 12)
    pdf.cell(0, 10, f"Genre: {safe_genre}", ln=True, align="C")
    
    pdf.ln(10)  # Line break
    
    # Content
    pdf.set_font("Arial", "", 12)
    pdf.multi_cell(0, 10, safe_content)
    
    return pdf.output(dest="S").encode("latin-1", errors="replace")
