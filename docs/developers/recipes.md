# Recipes

Each script reads your token from `IHT_TOKEN` and needs `requests`. Start each one with the `session` and `get` code from the [API guide](api.md).

## Deadlines in your calendar

The [calendar feed](api.md#calendar-feed) has lessons only. This script writes homework due dates to a file you can import. It needs `me:read`.

```python
def text(value):
    return value.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\r", "").replace("\n", "\\n")


lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//my homework//EN"]
for status in ("upcoming", "later"):
    for item in get("/v1/me/homework", status=status):
        if not item["due_date"]:
            continue
        lines += [
            "BEGIN:VEVENT",
            f"UID:{item['lesson_id']}@homework",
            f"DTSTAMP:{item['given_on'].replace('-', '')}T000000Z",
            f"DTSTART;VALUE=DATE:{item['due_date'].replace('-', '')}",
            f"SUMMARY:{text(item['subject']['name'] + ': homework')}",
            f"DESCRIPTION:{text(item['text'])}",
            "END:VEVENT",
        ]
lines.append("END:VCALENDAR")

with open("homework.ics", "w", encoding="utf-8", newline="") as out:
    out.write("\r\n".join(lines) + "\r\n")
```

## Marks in a sheet

```python
import csv

columns = ["lesson_avg", "midterm_avg", "final_avg", "semester_mark", "marks_count"]
with open("marks.csv", "w", encoding="utf-8-sig", newline="") as out:
    writer = csv.writer(out)
    writer.writerow(["semester", "subject", *columns])
    for semester in (1, 2, 3, 4):
        for row in get("/v1/me/grades", semester=semester)["rows"]:
            writer.writerow([semester, row["subject"]["name"], *(row[c] for c in columns)])
```

Open `marks.csv` in Excel or Google Sheets.

## Your own Telegram bot

This bot sends you today's lessons when you write `/today`. Create a bot with [@BotFather](https://t.me/BotFather). Set `BOT_TOKEN` and `MY_CHAT_ID` (your numeric Telegram ID).

```python
import datetime as dt
from zoneinfo import ZoneInfo

telegram = f"https://api.telegram.org/bot{os.environ['BOT_TOKEN']}"
me = int(os.environ["MY_CHAT_ID"])
zone = ZoneInfo("Asia/Tashkent")


def today():
    day = dt.datetime.now(zone).date().isoformat()
    lessons = get("/v1/me/timetable", **{"from": day, "to": day})
    return "\n".join(
        f"{dt.datetime.fromisoformat(x['starts_at']).astimezone(zone):%H:%M} {x['subject']['name']}"
        for x in lessons
        if x["status"] == "scheduled"
    ) or "No lessons today."


offset = 0
while True:
    updates = requests.get(f"{telegram}/getUpdates", params={"offset": offset, "timeout": 50}, timeout=60).json()
    for update in updates["result"]:
        offset = update["update_id"] + 1
        message = update.get("message")
        if message and message["chat"]["id"] == me and message.get("text") == "/today":
            requests.post(f"{telegram}/sendMessage", json={"chat_id": me, "text": today()}, timeout=30)
```

The check on `MY_CHAT_ID` matters. Without it, anyone who finds your bot can read your data. Do not offer the bot to other people and do not ask them for their tokens.
