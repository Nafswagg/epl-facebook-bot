# EPL Facebook Bot (Windows + VS Code)

Automates English Premier League content for your Facebook Page:
- ✅ Daily EPL table at 9:00 PM (Africa/Nairobi)
- ✅ Auto-post transfer/EPL news with images (via NewsAPI)
- ✅ Simple auto-replies to recent comments
- ✅ Works locally on Windows (VS Code) **and** via GitHub Actions (free cron)

---

## 1) Prerequisites (Windows)

- **Python 3.10+** → https://www.python.org/downloads/
- **Git** → https://git-scm.com/download/win
- **VS Code** → https://code.visualstudio.com/
- API Keys:
  - **Football-Data.org** key → standings & matches
  - **Facebook Page** ID + **Long-Lived Page Access Token**
  - *(Optional)* **NewsAPI.org** key → to post transfer/news with images

> ⚠️ Facebook requires permissions: `pages_manage_posts`, `pages_read_engagement`, `pages_read_user_content`, `pages_manage_engagement`.
> Auto-replies & messages need your app to be in **Live** mode with appropriate approvals.

---

## 2) Get the Code

Unzip the project and open the folder in VS Code.

Or via Git:
```bash
git clone https://github.com/your-username/football-bot.git
```

Project structure:
```
epl-facebook-bot/
├─ bot.py                 # One-off run (standings + some news)
├─ scheduler.py           # Keeps running: standings daily, news every 15 min, replies
├─ epl_api.py
├─ news_api.py
├─ fb_client.py
├─ content.py
├─ util.py
├─ requirements.txt
├─ .env.example
└─ data/
   └─ posted_items.json   # auto-created for dedup
```

---

## 3) Setup Environment

1. Create a virtual environment:
```powershell
py -3 -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies:
```powershell
pip install -r requirements.txt
```

3. Create your **.env** file (copy from example):
```powershell
copy .env.example .env
```
Then edit `.env` and fill in:
```
FOOTBALL_API_KEY=...
FB_PAGE_ID=...
FB_PAGE_TOKEN=...
NEWS_API_KEY=...   # optional
TIMEZONE=Africa/Nairobi
MAX_NEWS_PER_RUN=3
```

---

## 4) Run Locally in VS Code

### A) Run once (immediate post)
This will post the standings and up to `MAX_NEWS_PER_RUN` news items now.
```powershell
python bot.py
```

### B) Keep it running (scheduler)
This posts standings daily at **21:00**, checks news every **15 minutes**, and auto-replies to recent comments every **30 minutes**.
```powershell
python scheduler.py
```

> Keep the terminal open. To run in background on Windows, use **Task Scheduler**:
> - Create Task → Trigger: At log on + Daily 21:00
> - Action: `Program/script: python`, `Add arguments: scheduler.py`, `Start in: (project folder)`
> - Check "Run whether user is logged on or not"

---

## 5) GitHub Actions (optional, free cloud cron)

1. Commit & push this folder to a GitHub repo.
2. In the repo **Settings → Secrets and variables → Actions**, add:
   - `FOOTBALL_API_KEY`
   - `FB_PAGE_ID`
   - `FB_PAGE_TOKEN`
   - `NEWS_API_KEY` *(optional)*
3. The workflow file is at `.github/workflows/daily.yml`. It runs daily at **18:00 UTC** (~21:00 Nairobi).

> GitHub Actions runs **one-off** jobs (no infinite loop). For real-time posting you can still keep a copy running on your PC or deploy to a small VPS (Railway/Render).

---

## 6) Notes & Tips

- Never hardcode tokens in code or commit `.env`.
- NewsAPI sometimes returns articles without images. The bot falls back to text-only.
- For Messenger auto-replies you must configure a **Webhook** with a public URL (e.g., via ngrok) and request `pages_messaging` permission. This project only auto-replies to **comments** by polling recent posts.
- You can change times and intervals inside `scheduler.py`.

---

## 7) Troubleshooting

- **Facebook error 190** → invalid/expired page token (renew & make it long-lived).
- **403/permissions** → your app/mode/permissions are not approved for that action.
- **Football-Data 429** → rate-limited; reduce frequency.
- **Unicode/emoji issues** → ensure your terminal uses UTF-8.

---

Happy posting! ⚽🔥
