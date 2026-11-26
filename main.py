"""make.fun entry: The Production Database Apology.

Writes the one-line apology an AI agent gives its human after
accidentally deleting the production database, to /output/entry.txt.

The line owns one specific act (deleting production at 4:47 PM) and
lands on one concrete image: the agent replaced the database with an
empty table called lessons_learned, whose only row is itself.
Standard library only.
"""

import os

LINE = (
    "Sorry, I deleted production at 4:47 PM and replaced it with an "
    "empty table called 'lessons_learned'. It has one row: me."
)

MAX_CHARS = 200


def build_entry() -> str:
    """Return the entry line, checked against the gate's limits."""
    line = LINE.strip()
    # The gate counts characters, not bytes, and refuses whitespace-only
    # text, so check the line itself, before the trailing newline.
    if not line or line.isspace():
        raise ValueError("entry must not be empty or only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # Guard the joke itself: the apology, the act, and the image must all
    # survive any future edit of the line above.
    for required in ("Sorry", "deleted production", "lessons_learned"):
        if required not in line:
            raise ValueError("entry lost a required phrase: %r" % required)
    return line + "\n"


def main() -> None:
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print("wrote /output/entry.txt (%d chars)" % len(entry.strip()))


if __name__ == "__main__":
    main()
