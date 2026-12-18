#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting.

Brief: one English sentence, at most 20 words (gate: 1 to 150
characters in /output/entry.txt) - the funniest excuse an employee
could actually say to their boss after completely forgetting an
important meeting, judged pairwise on humor, originality and how
naturally it would come out of a real person's mouth.

Drafting notes: the crowded field will reach for traffic, a dead
alarm, a calendar notification that never fired, or a dog with
homework. This line skips the mishap entirely and blames the one
thing every boss already suspects is eating the company: another
meeting. The setup sounds like a perfectly ordinary excuse - stuck
in a meeting about cutting meetings - and then the final clause
turns it: the meeting worked, and the one it cut was this one.
The employee is not confessing to forgetting; they are reporting
a successful efficiency initiative, which is exactly the deadpan
confidence that makes a boss laugh instead of reaching for a
warning. Fourteen words, spoken in one breath, punchline last.
"""

from pathlib import Path

ENTRY = (
    "Sorry, I was in a meeting about cutting meetings, "
    "and we cut this one."
)

MAX_WORDS = 20   # brief limit: a single sentence of at most 20 words
MAX_CHARS = 150  # gate limit: /output/entry.txt holds 1 to 150 characters
OUT_FILE = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Gate the entry against the brief before it is emitted."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, limit {MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(line.split())} words, limit {MAX_WORDS}")
    if line != line.strip():
        raise ValueError("entry must not carry leading or trailing space")
    # One sentence only: exactly one terminal period, at the end,
    # and no other sentence-ending punctuation smuggled inside.
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if any(mark in line for mark in ("!", "?", ";", ":", "—")):
        raise ValueError("entry must stay one flat spoken sentence")
    # It has to sound like something said to a boss: it opens with
    # the apology, then every beat of the joke must survive an edit -
    # the other meeting, its subject, and the turn where this
    # meeting is the one that got cut.
    if not line.startswith("Sorry, "):
        raise ValueError("entry must open as an apology to the boss")
    for required in ("I was in a meeting",
                     "about cutting meetings",
                     "and we cut this one"):
        if required not in line:
            raise ValueError(f"entry lost a premise beat: {required!r}")
    if not line.endswith("we cut this one."):
        raise ValueError("the punchline must land on the final phrase")
    # The recycled excuses stay out entirely: no traffic, no alarm,
    # no calendar, no dog, no homework.
    for cliche in ("traffic", "alarm", "calendar", "notification",
                   "dog", "homework", "overslept", "forgot",
                   "reminder", "wifi", "internet"):
        if cliche in line.lower():
            raise ValueError(f"entry slipped into a cliché: {cliche!r}")
    # Plain ASCII, no links or mentions: nothing to distract the judge.
    if not line.isascii():
        raise ValueError("entry must stay plain ASCII")
    if "http" in line or "@" in line or "#" in line:
        raise ValueError("entry must not carry links, mentions or tags")
    # Word economy is judged: a sayable excuse does not sprawl, so
    # hold it well under the brief's ceiling.
    if len(line.split()) > 16:
        raise ValueError("entry sprawls past sayable-excuse economy")
    line.encode("utf-8")  # must round-trip as UTF-8
    return line


def main() -> None:
    text = validate(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
