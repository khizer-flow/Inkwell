from typing import List
import re
import requests
import pandas as pd

USER_AGENT = "trend-analytics-bot/0.1 by open-source-app"
SUBREDDITS = [
    "movies",
    "television",
    "screenwriting",
    "writing",
]


def _clean_text(text: str) -> str:
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def fetch_reddit_trends(limit: int = 100) -> pd.DataFrame:
    rows: List[dict] = []
    headers = {"User-Agent": USER_AGENT}
    per_sub = max(10, min(100, limit // max(1, len(SUBREDDITS))))

    for sub in SUBREDDITS:
        url = f"https://www.reddit.com/r/{sub}/hot.json?limit={per_sub}"
        try:
            resp = requests.get(url, headers=headers, timeout=10)
            if resp.status_code != 200:
                continue
            data = resp.json()
            for child in data.get("data", {}).get("children", []):
                d = child.get("data", {})
                rows.append(
                    {
                        "source": "reddit",
                        "subreddit": sub,
                        "title": _clean_text(d.get("title", "")),
                        "score": d.get("score", 0),
                    }
                )
        except Exception:
            continue

    df = pd.DataFrame(rows)
    if df.empty:
        return pd.DataFrame(columns=["source", "subreddit", "title", "score"])  # empty
    return df
