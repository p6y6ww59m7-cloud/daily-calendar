from datetime import date
from pathlib import Path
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
