# API guide

All examples use a [personal token](authentication.md#personal-tokens).

```bash
export IHT_TOKEN='<TOKEN>'
export IHT_API='https://api.ihsu.uz'
```

For Python, install `requests` and start every script with this:

```python
import os

import requests

API = "https://api.ihsu.uz"
session = requests.Session()
session.headers["Authorization"] = f"Bearer {os.environ['IHT_TOKEN']}"


def get(path, **params):
    response = session.get(API + path, params=params, timeout=30)
    response.raise_for_status()
    return response.json()
```

The routes on this page are for students.

## Marks

The grade table of a semester. `semester` is 1 to 4. Without it you get the current one.

```bash
curl "$IHT_API/v1/me/grades?semester=1" -H "Authorization: Bearer $IHT_TOKEN"
```

```python
grades = get("/v1/me/grades", semester=1)
print("GPA:", grades["gpa"])
for row in grades["rows"]:
    print(row["subject"]["name"], row["lesson_avg"], row["semester_mark"], row["marks_count"])
```

Numbers can be `null` when there is nothing to show yet. `synced_at` says when the data was last read from EMIS.

The marks of one day:

```bash
curl "$IHT_API/v1/me/grades/day?date=2026-10-05" -H "Authorization: Bearer $IHT_TOKEN"
```

## Timetable

Your lessons between two dates.

```bash
curl "$IHT_API/v1/me/timetable?from=2026-10-05&to=2026-10-11" -H "Authorization: Bearer $IHT_TOKEN"
```

```python
for lesson in get("/v1/me/timetable", **{"from": "2026-10-05", "to": "2026-10-11"}):
    room = lesson["room"]["name"] if lesson["room"] else "-"
    print(lesson["starts_at"], lesson["subject"]["name"], room, lesson["status"])
```

A cancelled lesson has `status` equal to `cancelled`.

## Homework

`status` is `upcoming` (default), `overdue`, `later` or `done`. You can also filter by `subject_id`, `from` and `to` (due date).

```bash
curl "$IHT_API/v1/me/homework?status=upcoming" -H "Authorization: Bearer $IHT_TOKEN"
```

```python
for item in get("/v1/me/homework", status="upcoming"):
    print(item["due_date"], item["subject"]["name"], item["text"])
```

`text` can be empty when the homework came only from EMIS. Look at `topic` and `emis_files` then.

Mark homework as done (needs `me:write`):

```bash
curl -X PUT "$IHT_API/v1/me/homework/$LESSON_ID/done" \
  -H "Authorization: Bearer $IHT_TOKEN" -H "Content-Type: application/json" \
  -d '{"done": true}'
```

```python
session.put(f"{API}/v1/me/homework/{lesson_id}/done", json={"done": True}, timeout=30).raise_for_status()
```

Hand in a text answer when `accepts_submissions` is `true` and the work is not graded yet. `LESSON_ID` is `lesson_id` from the homework list. This replaces your earlier answer and your teacher sees it.

```bash
curl -X PUT "$IHT_API/v1/me/homework/$LESSON_ID/submission" \
  -H "Authorization: Bearer $IHT_TOKEN" -H "Content-Type: application/json" \
  -d '{"text": "My answer"}'
```

```python
session.put(f"{API}/v1/me/homework/{lesson_id}/submission", json={"text": "My answer"}, timeout=30).raise_for_status()
```

## Files

A list of your files, newest first. The list is paged.

```bash
curl "$IHT_API/v1/me/files?limit=50" -H "Authorization: Bearer $IHT_TOKEN"
```

```python
cursor = None
while True:
    page = get("/v1/me/files", limit=50, **({"cursor": cursor} if cursor else {}))
    for file in page["items"]:
        print(file["name"], file["byte_size"], file["status"])
    cursor = page["next_cursor"]
    if not cursor:
        break
```

A personal token can list files. It cannot upload or download them. Use the web app for that, or an [AI app](mcp/index.md).

## Calendar feed

Get a private address of your lessons in iCalendar format. It needs `me:write`.

```bash
curl -X POST "$IHT_API/v1/me/calendar-token" -H "Authorization: Bearer $IHT_TOKEN"
```

```python
response = session.post(f"{API}/v1/me/calendar-token", timeout=30)
response.raise_for_status()
print(response.json()["url"])
```

The answer is `{"url": "https://api.ihsu.uz/ical/<secret>.ics"}`. Add it to your calendar app as a subscription.

- Anyone who has the address can read your timetable. No token is needed. Keep it secret.
- Every call makes a new address. The old one stops working.
- The feed has lessons, not homework. See [Recipes](recipes.md) for deadlines.
