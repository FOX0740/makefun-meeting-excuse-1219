#!/usr/bin/env python3
"""
The Funniest Excuse for Missing a Meeting (make.fun text mini).

Deliverable, per the kit RULES.txt:
  * A program in its own repository writes one short line to
    /output/entry.txt (here: $MAKEFUN_OUTPUT_DIR/entry.txt, default
    /output, so the same code can be tested locally).
  * The line is a single English sentence of at most 20 words: the
    funniest excuse an employee could actually say to their boss
    after completely forgetting an important meeting.
  * The sealed gate only checks that entry.txt is UTF-8 text of
    1 to 150 characters and not only white space.
  * The judge weighs, most important first: a funny, sayable excuse
    aimed at a boss; a laugh on first read with a surprising twist;
    freshness over recycled cliches (no dog-ate-my-homework, no
    stuck-in-traffic); natural spoken delivery; and the form itself.

Why this line:
  It opens like a defence ("I was so prepared..."), which makes a
  boss lean in expecting a heroic explanation, then confesses the
  real, very human failure in the last three words: the rehearsal
  counted.  The joke is self-deprecating rather than blaming a cat,
  a train or a phone, so it is genuinely sayable out loud, and the
  shower-rehearsal image is specific enough to feel fresh while
  still landing in one breath.  No preamble, no second sentence,
  no explanation tacked on: the punchline is the final word.
"""

import os
import re
from pathlib import Path

# The entry: one sentence, aimed at a boss, punchline last.
ENTRY = (
    "I was so prepared for this meeting I rehearsed it in the shower, "
    "then apparently decided the rehearsal counted."
)
# 19 words by plain whitespace splitting too (a free-standing dash
# would waste the 20th word), so every counting method stays legal.


def validate(text: str) -> None:
    """Assert every formal constraint in the rules before writing."""
    # Gate: UTF-8 text of 1 to 150 characters, not only white space.
    assert 1 <= len(text) <= 150, f"length {len(text)} outside 1..150"
    assert text.strip(), "entry must not be only white space"
    text.encode("utf-8")  # raises if not encodable

    # Task form: a single English sentence of at most 20 words.
    words = re.findall(r"[A-Za-z0-9']+", text)
    assert 1 <= len(words) <= 20, f"{len(words)} words, limit is 20"
    # Also legal under naive whitespace counting, the stricter test.
    assert len(text.split()) <= 20, "over 20 whitespace-separated tokens"
    assert text.endswith("."), "one sentence should end with a full stop"
    # Exactly one sentence terminator, and it is the final character:
    # no preamble sentence, no trailing explanation.
    terminators = [c for c in text if c in ".!?"]
    assert terminators == ["."], f"expected one sentence, got {terminators}"
    assert "\n" not in text, "the excuse is one short line"

    # Content cues the judge looks for: it must plainly be about the
    # missed meeting, not a generic apology that could fit anything.
    lowered = text.lower()
    assert "meeting" in lowered, "excuse should name the meeting"
    # Avoid the recycled cliches the brief explicitly calls out.
    for cliche in ("traffic", "dog ate", "alarm didn't", "phone died"):
        assert cliche not in lowered, f"recycled cliche: {cliche}"


def main() -> None:
    """Validate the line, then write it to the output directory."""
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write exactly the sentence plus a trailing newline; the gate
    # counts characters of the file, and 111 + 1 stays well inside
    # the 150-character limit (validate() checked the sentence).
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")


if __name__ == "__main__":
    main()
