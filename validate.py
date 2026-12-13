"""Validate the learning dataset, local links and generated offline workbook."""

from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re

from build_practice import build

ROOT = Path(__file__).resolve().parent


class WorkbookParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.external = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if "src" in attrs:
            self.external.append(attrs["src"])


def validate():
    dataset = json.loads((ROOT / "exercises.json").read_text(encoding="utf-8"))
    assert dataset["schema"] == "ai-training-practice-v1"
    tasks = dataset["tasks"]
    assert len(tasks) == 12, "update the documented task count if the set changes"
    assert len({t["id"] for t in tasks}) == len(tasks), "duplicate task IDs"
    assert len({t["skill"] for t in tasks}) == 6
    for task in tasks:
        for key in ("id", "skill", "title", "instructions", "prompt", "answer", "rationale", "review_prompt"):
            assert isinstance(task[key], str) and task[key].strip(), (task["id"], key)
        assert len(task["options"]) >= 2 and len(set(task["options"])) == len(task["options"])
        assert task["answer"] in task["options"]
    generated = (ROOT / "practice.html").read_text(encoding="utf-8")
    assert generated == build(), "practice.html is stale; run python3 build_practice.py"
    parser = WorkbookParser()
    parser.feed(generated)
    assert not parser.external, "the generated workbook must be a single offline file"
    assert all(n == 1 for n in Counter(parser.ids).values()), "duplicate HTML IDs"
    script = (ROOT / "practice.js").read_text(encoding="utf-8")
    for target in re.findall(r'(?:byId|text)\("([a-z-]+)"', script):
        assert target in parser.ids, "script target missing: " + target
    assert "connect-src 'none'" in generated
    assert "EXERCISE_DATA_PLACEHOLDER" not in generated
    assert "SCRIPT_HASH_PLACEHOLDER" not in generated
    for path in ROOT.glob("*.md"):
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if target.startswith(("https://", "http://", "#")):
                continue
            assert (ROOT / target.split("#")[0]).is_file(), (path.name, target)
    print("Validated 12 tasks, 6 categories, local Markdown links, script targets, and synchronized offline HTML.")


if __name__ == "__main__":
    validate()
