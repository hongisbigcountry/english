#!/usr/bin/env python3
"""Daily vocab pick: choose 10 words, bump learnCount, write data/today.json, print the push message.

Stdlib only. Run by .github/workflows/daily-vocab.yml (which handles commit/push and ntfy).
Selection = 1 highest-learnCount non-retired word (random tie-break) + 9 random others.
A word is auto-retired once its learnCount reaches RETIRE_AT (7).

Exit code 0 with "SKIP" on stdout's first line when nothing should be sent (not 8am LA / already sent).
Env:
  SCHEDULE  the cron string that fired (empty for manual runs → always acts)
  NOW_UTC   optional ISO timestamp override for testing
"""
import json
import os
import random
import sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
VOCAB = ROOT / "data" / "vocab.json"
TODAY = ROOT / "data" / "today.json"
TZ = ZoneInfo("America/Los_Angeles")
N = 10
RETIRE_AT = 7


def should_run(schedule: str, now_utc: datetime) -> bool:
    """For scheduled runs, act only for the cron whose UTC hour is 8am in LA today (DST-safe, delay-tolerant)."""
    if not schedule:
        return True
    cron_hour = int(schedule.split()[1])
    fired = now_utc.replace(hour=cron_hour, minute=0, second=0, microsecond=0)
    return fired.astimezone(TZ).hour == 8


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
    schedule = os.environ.get("SCHEDULE", "").strip()
    date = now.astimezone(TZ).date().isoformat()

    if not should_run(schedule, now):
        print("SKIP not 8am in America/Los_Angeles")
        return
    if schedule and TODAY.exists() and json.loads(TODAY.read_text()).get("date") == date:
        print("SKIP already sent today")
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
    print("\n".join(lines))


if __name__ == "__main__":
    sys.exit(main())
