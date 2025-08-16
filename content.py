from datetime import datetime

def standings_caption(teams: list[dict]) -> str:
    emojis = ['🥇','🥈','🥉','4⃣','5⃣','6⃣']
    lines = ["🏆 EPL TABLE - TOP 6 🏆\n"]
    for i, team in enumerate(teams[:6]):
        lines.append(f"{emojis[i]} {team['position']}. {team['team']['name']} - {team['points']} pts")
    lines.append("\n📅 Updated: " + datetime.now().strftime('%d/%m/%Y %H:%M'))
    lines.append("\nWhat’s your Top 4? 👇 #EPL #PremierLeague")
    return "\n".join(lines)

def news_caption(title: str, source: str | None = None) -> str:
    src = f" ({source})" if source else ""
    return f"🚨 Transfer Update: {title}{src}\n\nThoughts? 👇 #EPL #Transfers #Football"

def match_result_caption(match: dict) -> str:
    home = match['homeTeam']['name']
    away = match['awayTeam']['name']
    score = match.get('score', {}).get('fullTime', {})
    hs = score.get('home', '?')
    as_ = score.get('away', '?')
    return f"FT: {home} {hs}-{as_} {away} \nWho impressed you most? ⭐ #EPL"

def auto_reply_template(user_name: str | None = None) -> str:
    if user_name:
        return f"Thanks {user_name}! 🙌 What’s your prediction for the next matchday?"
    return "Thanks for commenting! 🙌 What’s your prediction for the next matchday?"
