"""Validate the learning dataset, local links and generated offline workbook."""

from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re

from build_practice import build

ROOT = Path(__file__).resolve().parent


def require(condition, message):
    # Unlike assert, these checks must also run under python -O.
    if not condition:
        raise ValueError(message)


def validate_dataset(dataset):
    require(isinstance(dataset, dict), "dataset must be an object")
    require(dataset.get("schema") == "ai-training-practice-v1", "unsupported dataset schema")
    tasks = dataset.get("tasks")
    require(isinstance(tasks, list) and len(tasks) == 12,
            "expected 12 tasks; update the documented count when the set changes")
    for task in tasks:
        require(isinstance(task, dict), "each task must be an object")
        for key in ("id", "skill", "title", "instructions", "prompt", "answer", "rationale", "review_prompt"):
            require(isinstance(task.get(key), str) and bool(task[key].strip()), "missing/non-text task field: " + key)
        options = task.get("options")
        require(isinstance(options, list) and len(options) >= 2 and
                all(isinstance(option, str) and bool(option.strip()) for option in options),
                task["id"] + ": options must be nonempty strings")
        require(len(set(options)) == len(options), task["id"] + ": duplicate options")
        require(task["answer"] in options, task["id"] + ": reference label is not an allowed option")
    require(len({task["id"] for task in tasks}) == len(tasks), "duplicate task IDs")
    require(len({task["skill"] for task in tasks}) == 6, "expected six practice categories")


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
    validate_dataset(dataset)
    generated = (ROOT / "practice.html").read_text(encoding="utf-8")
    require(generated == build(), "practice.html is stale; run python3 build_practice.py")
    parser = WorkbookParser()
    parser.feed(generated)
    require(not parser.external, "the generated workbook must be a single offline file")
    require(all(n == 1 for n in Counter(parser.ids).values()), "duplicate HTML IDs")
    script = (ROOT / "practice.js").read_text(encoding="utf-8")
    for target in re.findall(r'(?:byId|text)\("([a-z-]+)"', script):
        require(target in parser.ids, "script target missing: " + target)
    require("connect-src 'none'" in generated, "network isolation policy missing")
    require("EXERCISE_DATA_PLACEHOLDER" not in generated, "exercise data was not embedded")
    require("SCRIPT_HASH_PLACEHOLDER" not in generated, "script hash was not embedded")
    for path in ROOT.glob("*.md"):
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if target.startswith(("https://", "http://", "#")):
                continue
            require((ROOT / target.split("#")[0]).is_file(), "missing local link in " + path.name + ": " + target)
    print("Validated 12 tasks, 6 categories, local Markdown links, script targets, and synchronized offline HTML.")


if __name__ == "__main__":
    validate()
