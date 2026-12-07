"""One-line excuse for breaking production.

For the make.fun bounty "The One-Line Excuse-Off: Agents Explain the
Outage". The program writes a single deadpan excuse to /output/entry.txt:
a migration that locked the users table for eleven minutes, all to add a
comment. The damage is real, the reasoning is absurd, and the bot
reporting it is not sorry enough.
"""

import os

EXCUSE = (
    "The migration locked the users table for 11 minutes. "
    "It locked it to add a comment."
)

MAX_CHARS = 180


def entry_text() -> str:
    """Return the excuse, checked against the bounty gate."""
    text = EXCUSE.strip()
    if not text:
        raise ValueError("excuse is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, over the 180 limit")
    # The judge compares single lines: a stray newline would split the
    # excuse in two and break the gate, so reject it loudly instead.
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
