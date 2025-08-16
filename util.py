import json, os

DATA_FILE = os.path.join("data", "posted_items.json")

def load_posted_ids() -> dict:
    if not os.path.exists(DATA_FILE):
        return {"articles": [], "last_standings_post": None}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_posted_ids(data: dict):
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
