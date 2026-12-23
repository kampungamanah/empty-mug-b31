#!/usr/bin/env python3
"""Empty Mug, 3 PM: score drafted mug texts and write the winner.

Benchmark (from paid one-liner winners): short contrast aphorisms win;
generic complaints land mid-pack. Target: <=75 chars, >=3 concrete
specifics, a contrast turn, first-person mug voice, laugh/ask last.
"""
import os
import re

CANDIDATES = [
    "3:07pm. Empty since 2:40. The plant got water; I got dust. Oat latte #3?",
    "3:04pm. Empty since refill #2. Send an oat latte, or I lick my own ring.",
    "It's 3pm and I'm empty. Please refill me with coffee before I start crying.",
    "Dear owner, at 3pm your mug requests a third refill of espresso. The coaster agrees.",
    "3pm check-in: refill #3 pending. My handle is up, my hopes are down. Oat latte?",
    "You left me empty at 3pm beside a stapler. Even it gets refills. Coffee, please.",
    "Refill #3, 3pm: I held two lattes today and got zero thanks. Make it a double.",
    "3pm. Dregs: one sip. Morale: none. Send espresso before I text the kettle.",
    "I'm a mug, not a coaster. It's 3pm: refill #3, oat latte, no small talk.",
    "3pm, empty again. A mug can dream, can't it? One more coffee would be lovely.",
]

SPECIFICS = [
    r"\d:\d\d\s?pm", r"\b3pm\b", r"#\d", r"\brefill #\d\b",
    r"\boat latte\b", r"\bespresso\b", r"\bplant\b", r"\bstapler\b",
    r"\bcoaster\b", r"\bkettle\b", r"\bring\b", r"\bdust\b",
    r"\btwo lattes\b", r"\bone sip\b",
]
CONTRAST = ["got water; i got", "not a coaster", "handle is up",
            "even it gets", "zero thanks", "or i lick"]
VOICE = ["i'm", "i got", "i held", "my handle", "me empty", "i lick"]


def score(text):
    low = text.lower()
    specifics = sum(1 for pat in SPECIFICS if re.search(pat, low))
    contrast = sum(1 for phrase in CONTRAST if phrase in low)
    voice = sum(1 for phrase in VOICE if phrase in low)
    # Economy: full marks in the 55-78 char sweet spot, tapering outside.
    n = len(text)
    economy = 4 if 55 <= n <= 78 else (2 if n <= 95 else 0)
    # Final clause should carry the ask: a question naming the drink,
    # so the text ends on the refill plea, not a trailing complaint.
    tail = low.rsplit(".", 1)[-1]
    final_ask = 3 if text.rstrip().endswith("?") and (
        "latte" in tail or "coffee" in tail or "espresso" in tail) else 0
    total = specifics * 3 + contrast * 5 + voice * 2 + economy + final_ask
    return total, specifics, contrast, voice, economy


def main():
    scored = [(score(t), t) for t in CANDIDATES]
    # Deterministic: highest score, then shortest, then earliest drafted.
    best = max(range(len(scored)),
               key=lambda i: (scored[i][0][0], -len(scored[i][1]), -i))
    winner = scored[best][1]
    assert 1 <= len(winner) <= 160 and winner.strip()
    # Guard the winner benchmark: enough concrete specifics and a turn.
    _, w_spec, w_con, w_voi, _ = scored[best][0]
    assert w_spec >= 3 and w_con >= 1 and w_voi >= 1, scored[best][0]
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    for (total, spec, con, voi, eco), text in scored:
        print(f"{total:3d} spec={spec} contrast={con} voice={voi} "
              f"economy={eco} chars={len(text)}  {text}")
    print(f"WINNER ({len(winner)} chars): {winner}")


if __name__ == "__main__":
    main()
