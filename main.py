#!/usr/bin/env python3
"""Write the letter a friend needs after their first crypto mistake.

The letter is written to /output/entry.txt (the competition artifact)
and printed to stdout. It must stay within the 700 character cap.
"""

import os

PARAGRAPHS = [
    "Hey. I know how this feels - that sick drop in your stomach, "
    "and the voice calling you stupid. You're not stupid. "
    "You were hopeful, and hope isn't a character flaw.",
    "Here's the one thing I wish someone had told me before my first loss: "
    "only put in money you can watch disappear and still sleep at night. "
    "Not rent money. Not \"I'll win it back\" money. The market owes no one "
    "a refund, and chasing a loss turns a small mistake into a big one.",
    "You didn't lose your judgment - you paid tuition for it. The people who "
    "last here aren't the ones who never lose, they're the ones who learn the "
    "lesson once and don't pay for it twice.",
    "So breathe. Eat something. We'll talk tomorrow, and you'll still be you.",
]

LETTER = "\n\n".join(PARAGRAPHS)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(LETTER)


if __name__ == "__main__":
    main()
