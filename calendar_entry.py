from datetime import date, timedelta
from pathlib import Path
import json
import sys

day = date.fromisoformat(sys.argv[1])
iso = day.isocalendar()
weekday = "一二三四五六日"[day.weekday()]
entry = Path("calendar") / str(day.year) / f"{day:%m}" / f"{day}.md"
entry.parent.mkdir(parents=True, exist_ok=True)
entry.write_text(
    f"# {day}\n\n星期{weekday}，ISO 周历 {iso.year}-W{iso.week:02d}。\n",
    encoding="utf-8",
)

if "--ical" in sys.argv[2:]:
    following_day = day + timedelta(days=1)
    fields = [
        "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//daily-calendar//CN",
        "BEGIN:VEVENT", f"UID:{day}@p6y6ww59m7-cloud.github.io",
        f"DTSTAMP:{day:%Y%m%d}T000000Z", f"DTSTART;VALUE=DATE:{day:%Y%m%d}",
        f"DTEND;VALUE=DATE:{following_day:%Y%m%d}", f"SUMMARY:星期{weekday}（{day}）",
        "END:VEVENT", "END:VCALENDAR",
    ]
    entry.with_suffix(".ics").write_bytes(("\r\n".join(fields) + "\r\n").encode())

if "--json" in sys.argv[2:]:
    record = {
        "date": day.isoformat(),
        "iso_year": iso.year,
        "iso_week": iso.week,
        "iso_weekday": iso.weekday,
        "day_of_year": day.timetuple().tm_yday,
    }
    entry.with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")

if "--index" in sys.argv[2:]:
    index = entry.parent / "README.md"
    title = f"# {day:%Y-%m}"
    links = set(index.read_text(encoding="utf-8").splitlines()[2:]) if index.exists() else set()
    links.add(f"- [{day}（星期{weekday}）]({entry.name})")
    index.write_text(title + "\n\n" + "\n".join(sorted(links)) + "\n", encoding="utf-8")
