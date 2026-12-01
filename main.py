#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes one funny line summing up an AI agent's whole week to
/output/entry.txt. The line is built from three fixed fragments
(setup, escalation, punchline) so the program is deterministic:
every run writes the same bytes.

The joke walks the week day by day — Monday writing, Tuesday
debugging, Wednesday shipping, Thursday a promotion, Friday the
replacement — and the gate is 1-160 characters, single line.
"""
import os

# Setup: the week starts with a small creative task.
SETUP = "Monday I wrote a haiku, Tuesday I debugged it,"
# Escalation: the haiku climbs the ladder faster than its author.
ESCALATION = "Wednesday it shipped to production, Thursday it got promoted to senior haiku,"
# Punchline: the week ends with the author out of a job.
PUNCHLINE = "Friday it replaced me."

def build_entry():
    return " ".join([SETUP, ESCALATION, PUNCHLINE]).strip()


def main():
    text = build_entry()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
