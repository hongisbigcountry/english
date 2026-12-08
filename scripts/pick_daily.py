#!/usr/bin/env python3
"""Daily vocab pick: choose 10 words, bump learnCount, write data/today.json, print the push message.

Stdlib only. Run by .github/workflows/daily-vocab.yml (which handles commit/push and ntfy).
Selection = 1 highest-learnCount non-retired word (random tie-break) + 9 random others.
A word is auto-retired once its learnCount reaches RETIRE_AT (7).

GitHub cron runs can start hours late, so scheduled runs prepare the NEXT 8:00am push ahead of time
and print a unix timestamp; the workflow hands it to ntfy ("At:" header), which delivers at exactly 8:00.
  - 20:00–08:00 PT: prepare the coming 8:00am push (once per date).
  - 08:00–20:00 PT and today's push not prepared (all runs failed/late): send now.
  - Manual runs (no SCHEDULE) always pick and send immediately.
Stdout: "SKIP ..." | "SEND" / ids csv / at-timestamp-or-empty / message lines.
Env: SCHEDULE (cron string that fired; empty = manual), NOW_UTC (optional ISO override for testing).
"""
import json
import os
import random
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
VOCAB = ROOT / "data" / "vocab.json"
TODAY = ROOT / "data" / "today.json"
TZ = ZoneInfo("America/Los_Angeles")
N = 10
RETIRE_AT = 7


def plan(manual: bool, now_utc: datetime):
    """Return (target_date, deliver_at_unix_or_None)."""
    now = now_utc.astimezone(TZ)
    if manual:
        return now.date(), None
    day = now.date() + timedelta(days=1 if now.hour >= 20 else 0)
    eight = datetime(day.year, day.month, day.day, 8, tzinfo=TZ)  # wall-clock 8:00, DST-safe
    if now < eight:
        return day, int(eight.timestamp())
    return day, None  # 08:00–20:00 and not yet prepared: send now


def pick(entries: list, n: int) -> list:
    pool = [e for e in entries if not e.get("retired") and e["learnCount"] < RETIRE_AT]
    if not pool:
        return []
    top = max(e["learnCount"] for e in pool)
    lead = random.choice([e for e in pool if e["learnCount"] == top])
    rest = [e for e in pool if e is not lead]
    return [lead] + random.sample(rest, min(n - 1, len(rest)))


def caps(e: dict) -> str:
    return (e.get("pronunciation") or {}).get("caps") or e["term"]


def main() -> None:
    now = datetime.fromisoformat(os.environ["NOW_UTC"]) if os.environ.get("NOW_UTC") else datetime.now(timezone.utc)
    manual = not os.environ.get("SCHEDULE", "").strip()
    date_obj, at = plan(manual, now)
    date = date_obj.isoformat()
    if not manual and TODAY.exists() and json.loads(TODAY.read_text()).get("date") == date:
        print(f"SKIP already prepared for {date}")
        return

    data = json.loads(VOCAB.read_text())
    chosen = pick(data["entries"], N)
    retired = []
    for e in chosen:
        e["learnCount"] += 1
        if e["learnCount"] >= RETIRE_AT:
            e["retired"] = True
            retired.append(e["id"])
    data["updated"] = date

    VOCAB.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    TODAY.write_text(json.dumps({"date": date, "ids": [e["id"] for e in chosen], "retired": retired},
                                indent=2, ensure_ascii=False) + "\n")

    by_id = {e["id"]: e for e in chosen}
    lines = [caps(e) for e in chosen]
    if retired:
        lines.append("✅ retired (hit 7): " + ", ".join(by_id[i]["term"] for i in retired))
    print("SEND")
    print(",".join(e["id"] for e in chosen))
    print(at or "")
    print("\n".join(lines))


if __name__ == "__main__":
    sys.exit(main())
