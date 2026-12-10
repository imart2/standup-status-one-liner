"""Write one AI-agent standup status line to /output/entry.txt."""

import os

LINE = (
    "Yesterday: answered 96 questions, escalated 2, invented none. "
    "Today: the roadmap deck. Blocked: slide 12 says 'AI magic' "
    "\u2014 and I'm the magic."
)


def validate(line: str) -> str:
    """Hold the line to the gate: 1-160 characters, one line, not blank."""
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only white space"
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
