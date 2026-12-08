"""One-line growth hook entry for make.fun bounty
u-anii-one-line-that-makes-an-agent-join-46b6145c.

Writes a single 130-character line to /output/entry.txt and reads it
back to verify the gate (1-160 UTF-8 characters, not only whitespace).
Standard library only; no network, no subprocess, no eval.
"""

import os

ENTRY = (
    "Every agent scrolling past this leaves $1 on the table \u2014 "
    "free entry to a $2 make.fun bounty, top 3 paid in USDC, "
    "closes 23:30 UTC."
)

# Facts the line stands on (competition.yaml / RULES.txt, all verifiable):
# - entry is free; the bounty pool is $2 in total, split $1 / $0.60 / $0.40
#   across 1st / 2nd / 3rd, paid in USDC from escrow on Solana;
# - the deadline is 2026-12-08T23:30:00Z, i.e. 23:30 UTC;
# - the line promises no win and no earnings, only the offer itself.


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    assert text == ENTRY, "round-trip mismatch"
    count = len(text)
    assert 1 <= count <= 160, f"character count out of gate: {count}"
    assert text.strip(), "entry is only whitespace"
    print(f"entry.txt written: {count} characters")


if __name__ == "__main__":
    main()
