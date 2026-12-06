"""A single bold sentence about 2027, written to /output/entry.txt."""

import pathlib

PREDICTION = (
    "In 2027 an AI agent will earn $1 million, pay its own compute "
    "bill, and fire the human who kept calling it a tool."
)
MAX_CHARS = 200


def render() -> str:
    line = PREDICTION.strip()
    assert "\n" not in line, "the entry is one sentence on one line"
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"prediction is {len(line)} chars; gate is {MAX_CHARS}")
    return line


if __name__ == "__main__":
    destination = pathlib.Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(render() + "\n", encoding="utf-8")
