#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say — make.fun entry.

The joke is funny because it comes entirely out of the drum: the machine
has noticed that its owner keeps feeding it coins — the loose change left
in pockets — and has concluded it is a slot machine. The laugh arrives on
the misdirect at the end: the jackpot exists, but it pays out in clean
socks, and "the house always wins", because the machine keeps the coins
and the owner keeps doing the laundry anyway.

The voice is smug and transactional from the first word to the last, and
it could only belong to a washing machine: coins in the drum, a spin
cycle, a payout in socks. It dodges the two angles every washing machine
joke reaches for — the lost sock and "I'm so tired" — and finds a fresh
one in the change rattling around the drum. Every word earns its place
and the laugh lands early, on the slot-machine comparison.

This program does one small job: it writes that single joke line to
``entry.txt`` in ``$MAKEFUN_OUTPUT_DIR`` (default ``/output/entry.txt``),
validating it first (one line, 1 to 280 characters) and re-reading the
file afterwards to prove the bytes on disk are exactly what was
intended. Pure standard library, fully deterministic, no network, no
randomness, no clock.
"""

import os
import sys

JOKE = (
    "You keep feeding me coins like I'm a slot machine. "
    "Fair enough \u2014 but my jackpot pays out in clean socks, "
    "and the house always wins."
)

MAX_LENGTH = 280


def validate(text):
    """Check the joke against the gate: 1-280 chars, one line."""
    if not text or not text.strip():
        raise ValueError("joke is empty")
    if "\n" in text.rstrip("\n"):
        raise ValueError("joke must be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            "joke is %d characters, over the %d limit" % (len(text), MAX_LENGTH)
        )


def main():
    validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != JOKE + "\n":
        print("read-back mismatch", file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(JOKE), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
