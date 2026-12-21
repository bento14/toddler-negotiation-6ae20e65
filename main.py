"""Toddler's One-Line Negotiation — v2.

Second-pass restructure (thinking_revised): the first draft was one
flat string. Rebuilt in the order the judge reads it — the toddler's
offer to split the job ("You read the words, I read the pictures",
parallel child rhythm), then the arithmetic loophole as the payoff
("half a story, so we need two"). v1's eye category error needed an
inference beat and offered the parent no deal; v2 is an explicit
bargain whose joke is instant toddler maths. One spoken line, at
most 120 characters, written to /output/entry.txt.
"""

import os

PARENT_JOB = "You read the words"
TODDLER_JOB = "I read the pictures"
LOOPHOLE = "half a story, so we need two"
CHARACTER_CAP = 120


def entry():
    return f"{PARENT_JOB}, {TODDLER_JOB} — {LOOPHOLE}."


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert "\n" not in text and text.strip() == text
    # The joke is the split: two readers, half a story, two needed.
    assert text.count("read") == 2
    assert text.endswith("two.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
