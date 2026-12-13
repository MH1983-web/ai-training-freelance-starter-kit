"""Build the offline workbook from the original exercise dataset."""

import json
import base64
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def build():
    dataset = json.loads((ROOT / "exercises.json").read_text(encoding="utf-8"))
    payload = json.dumps(dataset, ensure_ascii=True).replace("<", "\\u003c").replace("&", "\\u0026")
    template = (ROOT / "practice-template.html").read_text(encoding="utf-8")
    script = (ROOT / "practice.js").read_text(encoding="utf-8")
    if "</script" in script.lower():
        raise ValueError("script cannot contain an HTML script terminator")
    digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
    return template.replace("EXERCISE_DATA_PLACEHOLDER", payload).replace(
        "PRACTICE_SCRIPT_PLACEHOLDER", script).replace("SCRIPT_HASH_PLACEHOLDER", digest)


if __name__ == "__main__":
    (ROOT / "practice.html").write_text(build(), encoding="utf-8")
    print("Built practice.html. Open it directly in your browser; no server is required.")
