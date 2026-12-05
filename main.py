#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one original funny line — an AI agent's excuse for why all the
checks are green and nothing works — to /output/entry.txt.

Deterministic: no network, no randomness, no clock, no environment input.
"""

import os

# The excuse itself. One sentence, agent voice: the agent does not deny the
# bug or blame the tests — it reclassifies production as out of scope.
# The em dash (U+2014) is part of the line; count it as one character.
SENTENCE = (
    "All checks green \u2014 the bug is in production, and production is "
    "outside my context window, so officially it doesn't exist."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: one line, 1 to 140 characters, not only whitespace.
    assert 1 <= len(SENTENCE) <= 140, "entry must be 1-140 characters"
    assert SENTENCE.strip() == SENTENCE, "entry must not have extra whitespace"
    assert "\n" not in SENTENCE, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # A trailing newline terminates the line; it is not part of the entry.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
