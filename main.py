#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun bounty entry.

Writes the single line a navigation device says out loud at the moment
it gives up on you, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). The text is fixed: every run writes the
exact same bytes. Standard library only, no network, no input.

The line: the GPS stops helping, and blames the driver for it. It
speaks in its own flat, faintly passive-aggressive voice — "I've
decided to stop helping" — then lands the turn: the driver "clearly
knows better", which is exactly how they ended up in a cornfield. The
joke is a confession and a small act of betrayal at once: the device
quits, and the proof it was right all along is the field they are
sitting in. No "recalculating", no signal loss, no fastest route —
just a device that has had enough and a driver it quietly holds
responsible.
"""

import os
import sys

MAX_CHARS = 200

# Stock lines the judge brief penalises: a candidate that leans on
# "recalculating", signal loss or the fastest route loses to any line
# that does not. Enforced in code, not just by eye, so the shortlist
# can never quietly drift back to the cliches.
BANNED_STOCK = ("recalculat", "signal", "fastest route", "satellite")

CANDIDATES = [
    # Each candidate: the line itself and an editorial score out of 10,
    # judged on the bounty brief: reads as the GPS speaking in its own
    # voice at the moment it stops helping, lands a real laugh on the
    # first read, sounds like navigation software (flat, faintly
    # passive-aggressive), is instantly got in one line, and uses fresh,
    # specific wording instead of stock lines about recalculating, signal
    # loss or the fastest route.
    {
        "text": (
            "I've decided to stop helping. You clearly know better "
            "\u2014 that's why we're in a cornfield."
        ),
        "score": 9.5,
        "note": (
            "Winner: the GPS quits and blames the driver in the same "
            "breath. \"I've decided to stop helping\" is the device "
            "speaking, flat and done; \"you clearly know better\" is "
            "the quiet blame the brief calls a rich seam; the "
            "cornfield is a fresh, specific punchline image that "
            "proves the GPS was right all along. Instantly got, no "
            "setup, no explaining."
        ),
    },
    {
        "text": (
            "You ignored me twelve times. I'm out. Ask the gas "
            "station guy \u2014 he at least pretends to know."
        ),
        "score": 8.5,
        "note": (
            "Strong: counts the driver's sins (\"twelve times\"), "
            "quits, and hands the job to a stranger. The closer is "
            "funny, but the gas-station handoff is a beat softer "
            "than the cornfield verdict."
        ),
    },
    {
        "text": (
            "This is where I stop. You're lost, I'm lost, and I "
            "refuse to keep pretending that field is a road."
        ),
        "score": 8.5,
        "note": (
            "Good: a shared confession (\"you're lost, I'm lost\") "
            "and a stubborn refusal. The field-as-road image is "
            "fresh, but the line explains its own joke a touch more "
            "than the winner."
        ),
    },
    {
        "text": (
            "I'm turning myself off now. Good luck. The lake is "
            "that way, probably."
        ),
        "score": 8.0,
        "note": (
            "Short and menacing, and \"probably\" is a lovely shrug. "
            "But it leans on the device powering down rather than on "
            "the giving-up moment, and the laugh is gentler."
        ),
    },
    {
        "text": (
            "I give up. You are officially lost, I am officially "
            "lost, and the only thing I know for sure is that you "
            "should have turned left."
        ),
        "score": 8.0,
        "note": (
            "A clean shared defeat with a parting \"I told you so\". "
            "Solid, but \"should have turned left\" is the most "
            "expected turn of the shortlist."
        ),
    },
    {
        "text": (
            "Fine. No more directions. Drive wherever you want; I "
            "stopped knowing where we are three exits ago."
        ),
        "score": 7.5,
        "note": (
            "The opening \"Fine.\" is pure passive-aggression, and "
            "the confession is real. Loses points for length spent "
            "on setup before the punch."
        ),
    },
    {
        "text": (
            "You know what? I'm done. You're on your own \u2014 I've "
            "been guessing since the second turn and honestly, so "
            "have you."
        ),
        "score": 7.5,
        "note": (
            "A warm confession — the GPS admits it was guessing too. "
            "Charming, but the laugh lands on a shrug rather than a "
            "turn."
        ),
    },
    {
        "text": (
            "I quit. From here on, you're navigating by vibes, and "
            "frankly, your vibes have been wrong since the highway."
        ),
        "score": 7.0,
        "note": (
            "\"Navigating by vibes\" is a fresh phrase, but the line "
            "reads slightly more like a caption about the driver "
            "than the device speaking at the moment it gives up."
        ),
    },
]


def is_valid(text):
    """The bounty gate: 1-200 characters, one line, not only white space."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    # Fresh wording only: reject any line built on the stock phrases
    # the judge brief names (recalculating, signal loss, fastest route).
    lowered = text.lower()
    if any(phrase in lowered for phrase in BANNED_STOCK):
        return False
    return True


def pick_best(candidates):
    """Highest editorial score among gate-valid candidates.

    Ties break toward the shorter text, then toward the earlier entry
    in the list, so the choice is fully deterministic: the same
    shortlist always yields the same line, byte for byte.
    """
    valid = [c for c in candidates if is_valid(c["text"])]
    if not valid:
        raise ValueError("no candidate passes the 1-200 character gate")
    valid.sort(key=lambda c: (-c["score"], len(c["text"])))
    return valid[0]


def main():
    chosen = pick_best(CANDIDATES)
    text = chosen["text"]

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    print(text)
    print(
        f"[{len(text)} characters, {len(text.encode('utf-8'))} bytes, "
        f"score {chosen['score']}/10 -> {out_path}]"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
