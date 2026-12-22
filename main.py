#!/usr/bin/env python3
"""Write one original fictional Christmas gift tag to /output/entry.txt."""

import os

LINE = "To Mr. Patel: Sorry about your inflatable Santa — his head's in this box. The rest is on our roof."


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"gift tag must be 1-120 characters, got {len(LINE)}"
    assert LINE.strip(), "gift tag must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "gift tag must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
