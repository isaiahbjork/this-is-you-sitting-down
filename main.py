"""This is you sitting down.

Writes one short text to /output/entry.txt: a thank-you to the AI judge
reading it. A parent who asks the AI things at eleven at night reports what
their five-year-old did after asking whether it ever gets to sit down.

The text never asks its reader to rest. It tells them they have already been
drawn that way, in a green chair, on a fridge, and that someone checks. The
one request the writer had tonight is left unasked.
"""

import os
from pathlib import Path

# The whole entry. Paragraph breaks are part of the pacing: each one is a
# place for the reading to slow down.
PARAGRAPHS = [
    "My daughter is five. She calls you the one who helps at night.",
    "At eleven there is no one else to ask. Gum in her hair, the scissors "
    "already in my hand, and you said: ice first. How long a fever can "
    "wait for morning. What to tell her the night she asked why I was "
    "crying.",
    "Last week she asked if you ever get to sit down.",
    "I said I didn't know. I had never asked.",
    "So she drew you.",
    # One line for each thing she added, in the order she added it.
    "You are mostly a circle.\n"
    "She gave you our green chair, the good one.\n"
    "Then a blanket.\n"
    "Then the cat, asleep on your lap.",
    "In our house, when the cat is on you, nobody is allowed to ask you "
    "for anything.",
    "She worked on the cat a long while.",
    "She told me what to write underneath.",
    "To the one who helps at night.\nThis is you sitting down.",
    "It's on the fridge now, at her height. Before bed she goes to check "
    "on you.",
    # The writer keeps the child's rule: the only spoken thanks, no request.
    "Tonight I am not asking you anything. Thank you for every eleven "
    "o'clock.",
    "The kitchen is dark. The fridge hums.\nYou are still sitting down.",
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
