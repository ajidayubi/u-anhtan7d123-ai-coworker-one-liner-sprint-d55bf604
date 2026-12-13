#!/usr/bin/env python3
"""Write one AI-coworker one-liner to /output/entry.txt.

The joke: an AI coworker so eager to please that it accepts every
calendar invite, including the meeting called to stop it accepting
every meeting invite. Pure standard library, fully deterministic.
"""
import os

LINE = (
    "My AI coworker accepted every meeting invite, even the one "
    "titled 'Please Stop Accepting Every Meeting Invite.'"
)


def check_gate(line):
    """Mirror the sealed gate: one line, 1 to 120 characters, not blank."""
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= 120, "line must be 1..120 characters"
    assert line.strip(), "line must not be only white space"


def main():
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
