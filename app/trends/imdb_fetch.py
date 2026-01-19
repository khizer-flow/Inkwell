from typing import List
import requests
import pandas as pd
from bs4 import BeautifulSoup

IMDB_CHART_URL = "https://www.imdb.com/chart/moviemeter/"
HEADERS = {"Accept-Language": "en-US,en;q=0.9", "User-Agent": "trend-analytics-bot/0.1"}


def fetch_imdb_trends(limit: int = 100) -> pd.DataFrame:
    try:
        resp = requests.get(IMDB_CHART_URL, headers=HEADERS, timeout=10)
        if resp.status_code != 200:
            return pd.DataFrame(columns=["source", "title", "score"])  # empty
        soup = BeautifulSoup(resp.text, "html.parser")
        items = []
        # IMDb may change structure; try robust selection
        for row in soup.select(".ipc-metadata-list-summary-item")[:limit]:
            title_el = row.select_one(".ipc-title__text")
            title = title_el.get_text(strip=True) if title_el else None
            if not title:
                continue
            # Use descending score proxy by order (top = higher score)
            items.append({"source": "imdb", "title": title, "score": 1.0})
        if not items:
            return pd.DataFrame(columns=["source", "title", "score"])  # empty
        df = pd.DataFrame(items)
        # Assign a simple rank-based score
        df["score"] = (len(df) - df.index).astype(float)
        return df
    except Exception:
        return pd.DataFrame(columns=["source", "title", "score"])  # empty
