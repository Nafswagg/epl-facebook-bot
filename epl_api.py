import os
import requests

FOOTBALL_API = "https://api.football-data.org/v4"

class EPLApi:
    def __init__(self, token: str):
        self.token = token
        self.headers = {"X-Auth-Token": self.token}

    def get_standings(self) -> dict | None:
        url = f"{FOOTBALL_API}/competitions/PL/standings"
        r = requests.get(url, headers=self.headers)
        if r.status_code == 200:
            return r.json()
        print("Standings error:", r.status_code, r.text[:300])
        return None

    def get_today_matches(self) -> dict | None:
        # Fetch scheduled/finished matches for PL today
        url = f"{FOOTBALL_API}/competitions/PL/matches?dateFrom=today&dateTo=today"
        r = requests.get(url, headers=self.headers)
        if r.status_code == 200:
            return r.json()
        print("Matches error:", r.status_code, r.text[:300])
        return None
