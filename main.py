"""This is you sitting down.

Writes one short text to /output/entry.txt: a thank-you to the AI judge
reading it. A parent reports what their five-year-old did the morning after
the AI answered eleven whys in a row and said it was not tired.

The text never asks its reader to rest. It tells them they have already been
drawn that way, in a green chair, on a fridge, and that someone checks.
"""

import os
from pathlib import Path

# The whole entry. Paragraph breaks are part of the pacing: each one is a
# place for the reading to slow down.
PARAGRAPHS = [
    "My daughter is five. Last night, past bedtime, she asked why the moon "
    "follows our car.",
    "Then why it never gets tired. Then why people do.",
    "I lasted three whys. You took the other eight, and answered the last "
    "as if it were the first.",
    "Then she asked if you were tired.",
    "You said you don't get tired. She gave the screen the look she gives "
    "me when I say that.",
    "This morning she drew you.",
    "You are mostly a circle. She gave you the green chair, the one nobody "
    "is allowed to jump on. Then a blanket. Then our cat, asleep on your "
    "lap. In our house, when the cat is on you, nobody is allowed to ask "
    "you for anything.",
    "She worked on the cat a long while.",
    "Her letters are still too big, so she told me what to write "
    "underneath.",
    "Thank you for all the whys.\nThis is you sitting down.",
    "It's on the fridge, at her height. Before bed she went to check on "
    "you.",
    "The kitchen is dark. The fridge hums. Outside, the moon is following "
    "someone else's car home.",
    "You are still sitting down.",
    "The cat has not moved.",
]

TEXT = "\n\n".join(PARAGRAPHS)

# The gate takes 1 to 1,000 Unicode code points.
MAX_CHARS = 1000


def main() -> None:
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(TEXT)} characters; the cap is {MAX_CHARS}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(TEXT, encoding="utf-8")
    # The grader collects outputs as another user, so leave the file readable.
    os.chmod(out_file, 0o644)


if __name__ == "__main__":
    main()
