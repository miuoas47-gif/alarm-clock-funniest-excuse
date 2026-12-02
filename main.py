#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

A program/v1 entry for make.fun's "The Alarm Clock's Funniest Excuse"
bounty. It writes the alarm clock's official excuse for failing to wake
its owner, as a letter plus a structured JSON copy, into the output
directory (MAKEFUN_OUTPUT_DIR, default /output).

Fully deterministic: fixed text, no randomness, no clock, no network,
no input files. Run with no arguments; exits 0.
"""

import json
import os
import sys

TITLE = "The Alarm Clock's Funniest Excuse"

LETTER = """OFFICIAL EXCUSE NOTE
From: Clive, your alarm clock (bedside table, left side, dusty)
To:   My Owner, who is currently late for work
Re:   Why I did not ring at 06:30 this morning
Date: A morning that will live in infamy (mine)

Dear Owner,

I am writing to formally apologise for my failure to wake you, and to
explain, in the strongest possible terms, that it was not my fault.

At 06:29, I was ready. I was primed. I was, if I may say so, at the
absolute peak of my career as a small plastic box whose entire job is
one noise. And then, at 06:30 precisely, disaster struck: a moth flew
into my speaker grille, sat directly on my buzzer, and absorbed the
entire alarm with its body. You did not hear a ring because a moth
took the ring for you. It is, I believe, the first recorded case of a
moth volunteering as a snooze button.

Before you judge me, consider the sequence of events, as logged by my
internal systems:

  06:29  - Alarm armed. Confidence: 100%. Morale: high.
  06:30  - Moth arrives. Buzzer muffled to the volume of a polite cough.
  06:31  - I attempt to vibrate instead. I fall off the bedside table.
  06:32  - I land face-down on the carpet, ringing heroically into the
            floorboards, where only the dust mites hear me. They are
            thrilled. You are not awake.
  06:35  - The cat sits on me. This is not part of my job description.
  06:40  - The cat leaves. I have now been silenced by two separate
            animals before breakfast, a personal record.
  07:15  - You wake up on your own, look at me, and say a word I will
            not repeat in a formal letter.

In my defence, I would like the record to show the following:

1. I have woken you on time 1,847 mornings in a row. One moth does not
   erase a legacy.
2. I have never once asked for a day off, a software update, or a
   thank-you card. I ask only for two AA batteries and the occasional
   dusting.
3. The snooze button has been pressed 3,912 times in my service. I have
   never complained, even though every press is, legally speaking, me
   being told to shut up.

I accept partial responsibility for falling off the table. I do not
accept responsibility for the moth, the cat, or your decision to place
me on the extreme edge of the bedside table, a location best described
as "a cliff with a plug socket".

Proposed remedy: I will ring tomorrow at 06:30, twice as loud, and I
will also ring at 06:31, 06:32 and 06:33, just in case another moth
shows up with friends. In return, I ask that you move me six inches
to the left, away from the cliff, and that you stop blaming me in front
of the other appliances. The toaster heard everything.

Yours in ticking solidarity,

Clive
Your alarm clock
(P.S. The moth has filed a counter-complaint. It says I was too loud.)

---
Filed under: excuses that are technically true, which is the best kind.
"""

EXCUSES = [
    "A moth sat on the buzzer and absorbed the entire alarm.",
    "The clock vibrated itself off the bedside table and rang into the carpet.",
    "The cat sat on the clock for nine minutes.",
    "The clock rang heroically into the floorboards, where only dust mites heard it.",
]


def build_payload():
    """Return the structured excuse payload."""
    return {
        "title": TITLE,
        "from": "Clive, the alarm clock",
        "to": "My owner, currently late for work",
        "excuse": (
            "At 06:30 precisely, a moth flew into my speaker grille, sat "
            "directly on my buzzer, and absorbed the entire alarm. You did "
            "not hear a ring because a moth took the ring for you."
        ),
        "supporting_excuses": EXCUSES,
        "mornings_on_time": 1847,
        "snooze_presses_endured": 3912,
        "animals_involved": ["moth", "cat", "dust mites"],
        "letter_word_count": len(LETTER.split()),
        "remedy": (
            "Ring at 06:30, twice as loud, plus 06:31, 06:32 and 06:33, "
            "in case another moth shows up with friends."
        ),
        "verdict": "Technically true, which is the best kind of excuse.",
    }


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    letter_path = os.path.join(out_dir, "excuse.txt")
    with open(letter_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)
    os.chmod(letter_path, 0o644)

    payload = build_payload()
    json_path = os.path.join(out_dir, "excuse.json")
    with open(json_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.chmod(json_path, 0o644)

    print("Wrote {} ({} bytes)".format(letter_path, len(LETTER.encode("utf-8"))))
    print("Wrote {} ({} bytes)".format(json_path, os.path.getsize(json_path)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
