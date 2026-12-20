"""Funniest One-Line Alarm Clock Review entry.

Writes exactly one funny one-line review of an alarm clock to
/output/entry.txt.
"""
import os

LINE = "★★★★★ for the battery: it died at 6:16, one minute before my 6:17 alarm. Never slept better. Would let it die again."

MAX_CHARS = 140


def validate(line):
    # The gate accepts 1-140 UTF-8 characters of non-blank text; the task
    # asks for a single line, so refuse anything outside that rather than
    # submit an invalid review.
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
    )
    return line


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
