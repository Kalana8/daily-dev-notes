"""Updates heartbeat/status.json and heartbeat/HISTORY.md with a run record."""
import datetime as dt
import json
import os
import pathlib

now = dt.datetime.now(dt.timezone.utc)
hb_dir = pathlib.Path("heartbeat")
hb_dir.mkdir(exist_ok=True)

status_path = hb_dir / "status.json"
try:
    status = json.loads(status_path.read_text(encoding="utf-8"))
except (FileNotFoundError, json.JSONDecodeError):
    status = {"total_runs": 0, "days": []}

today = now.strftime("%Y-%m-%d")
status["total_runs"] = int(status.get("total_runs", 0)) + 1
days = status.get("days", [])
if today not in days:
    days.append(today)
status["days"] = days[-400:]
status["days_active"] = len(status["days"])
status["last_run_utc"] = now.isoformat(timespec="seconds")
status["last_trigger"] = os.environ.get("GITHUB_EVENT_NAME", "manual")

status_path.write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")

history = hb_dir / "HISTORY.md"
if not history.exists():
    history.write_text("# Heartbeat history\n\n| Run | Time (UTC) | Trigger |\n|---|---|---|\n", encoding="utf-8")
with history.open("a", encoding="utf-8") as f:
    f.write(f"| {status['total_runs']} | {now:%Y-%m-%d %H:%M} | {status['last_trigger']} |\n")

print(f"Heartbeat #{status['total_runs']} recorded for {today}")
