from typing import Dict
import io
import pandas as pd
import plotly.express as px
from wordcloud import WordCloud


def _extract_keywords(series: pd.Series) -> str:
    if series.empty:
        return ""
    text = " ".join(series.astype(str).tolist())
    return text


def analyze_trends_and_build_figs(reddit_df: pd.DataFrame, imdb_df: pd.DataFrame) -> Dict[str, object]:
    figs: Dict[str, object] = {}

    # Genre/tone/theme are not directly available; infer rough proxies from subreddit and keywords
    if not reddit_df.empty:
        # Word cloud from Reddit titles
        text = _extract_keywords(reddit_df["title"])
        if text:
            wc = WordCloud(width=800, height=400, background_color="white").generate(text)
            img_bytes = io.BytesIO()
            wc.to_image().save(img_bytes, format="PNG")
            img_bytes.seek(0)
            figs["wordcloud_img"] = img_bytes

        by_sub = reddit_df.groupby("subreddit")["score"].mean().reset_index()
        if not by_sub.empty:
            figs["tone_bar"] = px.bar(by_sub, x="subreddit", y="score", title="Reddit Avg Score by Subreddit")

    if not imdb_df.empty:
        top_titles = imdb_df.head(15)
        if not top_titles.empty:
            figs["genre_bar"] = px.bar(top_titles, x="title", y="score", title="IMDb MOVIEmeter Top (proxy score)")

    # Placeholder theme bar combining sources by simple count
    combined = []
    if not reddit_df.empty:
        combined += reddit_df["title"].dropna().tolist()
    if not imdb_df.empty:
        combined += imdb_df["title"].dropna().tolist()

    if combined:
        df_counts = (
            pd.Series(combined)
            .str.lower()
            .str.extractall(r"(love|war|space|mystery|crime|family|future|magic)")
            .dropna()
            .value_counts()
            .reset_index(name="count")
            .rename(columns={0: "theme"})
        )
        if not df_counts.empty:
            figs["theme_bar"] = px.bar(df_counts, x="theme", y="count", title="Theme Keyword Frequency (proxy)")

    return figs
