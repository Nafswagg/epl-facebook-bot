import os
import requests
from datetime import datetime, timezone

NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

class NewsClient:
    def __init__(self, api_key: str | None):
        self.api_key = api_key

    def get_epl_news(self, page_size: int = 5) -> list[dict]:
        if not self.api_key:
            return []
        # Focus on EPL + transfers
        params = {
            "q": "(Premier League OR EPL) AND (transfer OR signing OR contract OR bid OR deal OR loan)",
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": page_size,
            "apiKey": self.api_key,
        }
        r = requests.get(NEWS_ENDPOINT, params=params)
        if r.status_code != 200:
            print("News API error:", r.status_code, r.text[:300])
            return []
        data = r.json()
        articles = data.get("articles", [])
        out = []
        for a in articles:
            out.append({
                "id": a.get("url"),  # use URL as unique ID
                "title": a.get("title"),
                "description": a.get("description") or "",
                "url": a.get("url"),
                "image_url": a.get("urlToImage"),
                "publishedAt": a.get("publishedAt"),
                "source": (a.get("source") or {}).get("name"),
            })
        return out
