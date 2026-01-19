from typing import Optional
import time

from langchain_community.llms import HuggingFaceEndpoint

from app.config import get_env, HUGGINGFACE_TOKEN_ENV


SYSTEM_PROMPT = (
    "You are a helpful creative writing assistant. Generate concise, vivid prose."
)


def _build_prompt(genre: str, theme: str, tone: str, content_type: str, additional_notes: str, target_words: int, specific_edit: Optional[str]) -> str:
    edit_hint = f"\nRegenerate or improve around: '{specific_edit}'." if specific_edit else ""
    structure_hint = (
        "For Script: Use minimal scene headings and short dialogues."
        if content_type.lower() == "script"
        else "For Story: Use 2–3 paragraphs, cohesive narration."
    )
    return (
        f"{SYSTEM_PROMPT}\n"
        f"Content type: {content_type}. Genre: {genre}. Theme: {theme}. Tone: {tone}.\n"
        f"Target length: {target_words} words. {structure_hint}\n"
        f"Notes: {additional_notes or 'none'}." + edit_hint + "\n"
        "Ensure output is between 200 and 300 words when target <= 300."
    )


def _fallback_generate(prompt: str) -> str:
    base = (
        "[Fallback Generation]\n"
        "This is a concise sample output produced without external LLM. Replace with your Hugging Face token to get high-quality generations.\n"
        "Prompt summary: "
    )
    snippet = prompt[:220].replace("\n", " ")
    return base + snippet + "..."


def generate_content(
    genre: str,
    theme: str,
    tone: str,
    content_type: str,
    additional_notes: Optional[str],
    target_words: int,
    specific_edit: Optional[str],
    model_id: Optional[str] = None,
    temperature: float = 0.7,
) -> str:
    prompt = _build_prompt(genre, theme, tone, content_type, additional_notes or "", target_words, specific_edit)

    token = get_env(HUGGINGFACE_TOKEN_ENV)
    if not token:
        return _fallback_generate(prompt)

    resolved_model = model_id or get_env("HF_MODEL_ID", "mistralai/Mistral-7B-Instruct-v0.2")

    llm = HuggingFaceEndpoint(
        repo_id=resolved_model,
        temperature=float(temperature),
        max_new_tokens=400,
        top_p=0.9,
        huggingfacehub_api_token=token,
    )

    start = time.time()
    try:
        result = llm.invoke(prompt)
    except Exception:
        result = _fallback_generate(prompt)
    _ = time.time() - start
    if isinstance(result, str):
        return result.strip()
    return str(result)
