import os
import pytz
from datetime import datetime
from dotenv import load_dotenv

from epl_api import EPLApi
from news_api import NewsClient
from fb_client import FacebookClient
from content import standings_caption, news_caption
from util import load_posted_ids, save_posted_ids

def main():
    load_dotenv()
    tz = pytz.timezone(os.getenv("TIMEZONE", "Africa/Nairobi"))

    football_key = os.getenv("FOOTBALL_API_KEY")
    news_key = os.getenv("NEWS_API_KEY")
    page_id = os.getenv("FB_PAGE_ID")
    page_token = os.getenv("FB_PAGE_TOKEN")

    if not all([football_key, page_id, page_token]):
        raise SystemExit("Missing required env vars: FOOTBALL_API_KEY, FB_PAGE_ID, FB_PAGE_TOKEN")

    epl = EPLApi(football_key)
    news = NewsClient(news_key)
    fb = FacebookClient(page_id, page_token)

    state = load_posted_ids()

    # --- Post standings (Top 6) ---
    standings = epl.get_standings()
    if standings:
        top = standings["standings"][0]["table"]
        cap = standings_caption(top)
        print("Posting EPL standings...")
        fb.post_text(cap)
        state["last_standings_post"] = datetime.now(tz).isoformat()

    # --- Post recent transfer/news items (dedup) ---
    max_news = int(os.getenv("MAX_NEWS_PER_RUN", "3"))
    if news_key:
        items = news.get_epl_news(page_size=max_news * 2)  # fetch extra, we will dedup
        posted = 0
        for item in items:
            if posted >= max_news:
                break
            if item["id"] in state["articles"]:
                continue
            caption = news_caption(item["title"], item.get("source"))
            if item.get("image_url"):
                print("Posting news with image...", item["title"][:80])
                fb.post_photo(item["image_url"], caption)
            else:
                print("Posting news (text only)...", item["title"][:80])
                fb.post_text(caption + f"\n\nRead more: {item['url']}")
            state["articles"].append(item["id"])
            posted += 1

    save_posted_ids(state)
    print("Done.")

if __name__ == "__main__":
    main()
