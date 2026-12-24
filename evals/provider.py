import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def call_api(prompt: str, options: dict, context: dict) -> dict:
    vars_dict = context.get("vars") or {}
    query = vars_dict.get("query") or prompt

    result = subprocess.run(
        [sys.executable, str(ROOT / "app.py"), "ask", query],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=120,
    )
    if result.returncode != 0:
        return {"error": result.stderr.strip() or result.stdout.strip()}

    return {"output": result.stdout.strip()}
