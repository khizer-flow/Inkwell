from typing import Optional

from langchain_community.llms import HuggingFaceEndpoint

from app.config import get_env, HUGGINGFACE_TOKEN_ENV


def _fallback_list(title: str, items: list[str]) -> str:
    return title + "\n- " + "\n- ".join(items)


def _make_llm():
    token = get_env(HUGGINGFACE_TOKEN_ENV)
    if not token:
        return None
    model_id = get_env("HF_MODEL_ID", "mistralai/Mistral-7B-Instruct-v0.2")
    return HuggingFaceEndpoint(
        repo_id=model_id,
        temperature=0.6,
        max_new_tokens=200,
        top_p=0.9,
        huggingfacehub_api_token=token,
    )


def suggest_characters(genre: str, theme: str, tone: str) -> str:
    llm = _make_llm()
    prompt = (
        "List 5 compelling character concepts with one-line hooks each.\n"
        f"Genre: {genre}. Theme: {theme}. Tone: {tone}.\n"
        "Format as a bullet list without numbering."
    )
    if not llm:
        return _fallback_list(
            "Characters (fallback)",
            [
                "A conflicted protagonist torn between duty and desire",
                "A mentor hiding a painful past",
                "An antagonist whose goal appears noble",
                "A sidekick whose humor masks fear",
                "A wildcard with shifting loyalties",
            ],
        )
    try:
        return llm.invoke(prompt).strip()
    except Exception:
        return _fallback_list(
            "Characters (fallback)",
            [
                "A conflicted protagonist torn between duty and desire",
                "A mentor hiding a painful past",
                "An antagonist whose goal appears noble",
                "A sidekick whose humor masks fear",
                "A wildcard with shifting loyalties",
            ],
        )


def suggest_dialogues(genre: str, theme: str, tone: str) -> str:
    llm = _make_llm()
    prompt = (
        "Write 5 short two-line dialogue exchanges capturing subtext and tone.\n"
        f"Genre: {genre}. Theme: {theme}. Tone: {tone}.\n"
        "Format as hyphen bullets. Keep each exchange under 25 words."
    )
    if not llm:
        return _fallback_list(
            "Dialogues (fallback)",
            [
                "A: We keep moving. B: Even if we don't like where it leads?",
                "A: You knew. B: I hoped you'd never ask.",
                "A: That's not courage. B: It's practice.",
                "A: Promise me honesty. B: Then don't ask for comfort.",
                "A: We're late. B: For the first time, that's mercy.",
            ],
        )
    try:
        return llm.invoke(prompt).strip()
    except Exception:
        return _fallback_list(
            "Dialogues (fallback)",
            [
                "A: We keep moving. B: Even if we don't like where it leads?",
                "A: You knew. B: I hoped you'd never ask.",
                "A: That's not courage. B: It's practice.",
                "A: Promise me honesty. B: Then don't ask for comfort.",
                "A: We're late. B: For the first time, that's mercy.",
            ],
        )


def suggest_scenes_and_themes(genre: str, theme: str, tone: str) -> str:
    llm = _make_llm()
    prompt = (
        "Propose 4 scene ideas and 4 thematic beats for a short piece.\n"
        f"Genre: {genre}. Theme: {theme}. Tone: {tone}.\n"
        "Return two bullet lists titled 'Scenes' and 'Themes'."
    )
    if not llm:
        return (
            _fallback_list(
                "Scenes (fallback)",
                [
                    "A quiet rooftop confession amid city noise",
                    "A betrayal revealed through a misplaced keepsake",
                    "A chase through a liminal, fog-drenched market",
                    "A final choice under a failing neon sign",
                ],
            )
            + "\n\n"
            + _fallback_list(
                "Themes (fallback)",
                [
                    "Truth vs. survival",
                    "Memory as unreliable witness",
                    "Power's cost in intimate spaces",
                    "Redemption through uncomfortable honesty",
                ],
            )
        )
    try:
        return llm.invoke(prompt).strip()
    except Exception:
        return (
            _fallback_list(
                "Scenes (fallback)",
                [
                    "A quiet rooftop confession amid city noise",
                    "A betrayal revealed through a misplaced keepsake",
                    "A chase through a liminal, fog-drenched market",
                    "A final choice under a failing neon sign",
                ],
            )
            + "\n\n"
            + _fallback_list(
                "Themes (fallback)",
                [
                    "Truth vs. survival",
                    "Memory as unreliable witness",
                    "Power's cost in intimate spaces",
                    "Redemption through uncomfortable honesty",
                ],
            )
        )
