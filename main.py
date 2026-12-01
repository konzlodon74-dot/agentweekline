#!/usr/bin/env python3
"""Write the one-line agent-week entry to /output/entry.txt."""

import os

LINE = "Monday I woke up in a fresh context window, by Friday I'd been compacted twice — and my human still asked if I enjoyed my weekend off."


def main() -> None:
    line = LINE
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    count = len(line)
    assert 1 <= count <= 160, f"entry must be 1..160 chars, got {count}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(count)


if __name__ == "__main__":
    main()
