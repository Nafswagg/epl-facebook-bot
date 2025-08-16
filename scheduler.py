import os, time, pytz, schedule
from datetime import datetime
from dotenv import load_dotenv

from epl_api import EPLApi
from news_api import NewsClient
from fb_client import FacebookClient
from content import standings_caption, news_caption, auto_reply_template
from util import load_posted_ids, save_posted_ids

def run_standings(fb: FacebookClient, epl: EPLApi, state: dict, tz):
    data = epl.get_standings()
    if not data:
        print("[standings] No data")
        return
    top = data["standings"][0]["table"]
    cap = standings_caption(top)
    print("[standings] posting top 6...")
    fb.post_text(cap)
    state["last_standings_post"] = datetime.now(tz).isoformat()
    save_posted_ids(state)

def run_news(fb: FacebookClient, news: NewsClient, state: dict, max_news: int = 2):
    if not news.api_key:
        print("[news] NEWS_API_KEY not set; skipping news")
        return
    items = news.get_epl_news(page_size=max_news * 3)
    posted = 0
    for it in items:
        if posted >= max_news:
            break
        if it["id"] in state["articles"]:
            continue
        caption = news_caption(it["title"], it.get("source"))
        if it.get("image_url"):
            fb.post_photo(it["image_url"], caption)
        else:
            fb.post_text(caption + f"\n\nRead more: {it['url']}")
        state["articles"].append(it["id"])
        posted += 1
    save_posted_ids(state)
    print(f"[news] posted {posted} new items")


def reply_to_recent_comments(fb: FacebookClient, limit_posts: int = 3, limit_comments: int = 10):
    # Basic auto-reply: checks most recent posts and replies to top-level comments.
    # NOTE: Requires pages_manage_engagement + pages_read_user_content permissions.
    posts = fb.list_recent_posts(limit=limit_posts)
    if not posts or not posts.get("data"):
        print("[replies] no recent posts found")
        return
    for p in posts["data"]:
        post_id = p["id"]
        comments = fb.get_comments_for_post(post_id, limit=limit_comments)
        for c in (comments.get("data") or []):
            comment_id = c["id"]
            user = (c.get("from") or {}).get("name")
            msg = auto_reply_template(user)
            fb.reply_to_comment(comment_id, msg)
    print("[replies] processed recent comments")


def main():
    load_dotenv()
    tz = pytz.timezone(os.getenv("TIMEZONE", "Africa/Nairobi"))

    football_key = os.getenv("FOOTBALL_API_KEY")
    news_key = os.getenv("NEWS_API_KEY")
    page_id = os.getenv("FB_PAGE_ID")
    page_token = os.getenv("FB_PAGE_TOKEN")
    max_news = int(os.getenv("MAX_NEWS_PER_RUN", "3"))

    if not all([football_key, page_id, page_token]):
        raise SystemExit("Missing required env vars: FOOTBALL_API_KEY, FB_PAGE_ID, FB_PAGE_TOKEN")

    epl = EPLApi(football_key)
    news = NewsClient(news_key)
    fb = FacebookClient(page_id, page_token)
    state = load_posted_ids()

    # Schedules (Africa/Nairobi time assumed at system level)
    schedule.every().day.at("21:00").do(run_standings, fb=fb, epl=epl, state=state, tz=tz)
    schedule.every(15).minutes.do(run_news, fb=fb, news=news, state=state, max_news=max_news)
    schedule.every(30).minutes.do(reply_to_recent_comments, fb=fb, limit_posts=3, limit_comments=15)

    print("Scheduler started. Standings at 21:00 daily, news every 15 min, replies every 30 min.")
    while True:
        schedule.run_pending()
        time.sleep(5)

if __name__ == "__main__":
    main()
