#!/usr/bin/env python3
"""Solana lowest-price call for the next 24 hours.

Build-time anchor (2026-12-08 ~14:30 UTC, multiple public sources):
  * SOL spot ~$59.70, sliding after a -17% week
  * today's low so far $58.68; Dec 7 low $58.94; Dec 6 low $56.49
  * Dec 5 flash low $53.02 — the nearest hard shelf below

The call: the slide does not stop at today's $58.68 floor. It revisits
the Dec 5 crime scene, stopping just above it at $54.20, one more leg
down in a week that has only known lower lows.
"""

import os

# The call, chosen from a 22-candidate pool spanning 12 distinct
# mechanisms (support break, momentum, wick, shelf break, inanimate
# narrator, role reversal, absurd escalation, literal reading, event
# anchor, anachronism, escalation ladder, stop-hunt) through a
# uniqueness screen and a head-to-head tournament with 3x re-judged
# semifinal and final rounds under the competition's own rubric:
# exact price first, then boldness, then a concrete reason.
CALL = (
    "Lowest $54.20 \u2014 SOL revisits the Dec 5 crime scene at $53 "
    "and leaves fingerprints at $54.20."
)

# Anchors the call is argued from (recorded at build time).
ANCHORS = {
    "spot_usd": 59.70,
    "low_today_usd": 58.68,
    "low_dec_7_usd": 58.94,
    "low_dec_6_usd": 56.49,
    "low_dec_5_usd": 53.02,
    "week_change_pct": -17.0,
}


PREDICTION_USD = 54.20


def validate_consistency() -> None:
    """Internal-consistency check: the call must sit below today's low
    and above the Dec 5 flash low, and the price written in the CALL
    text must match the prediction number exactly."""
    assert ANCHORS["low_dec_5_usd"] < PREDICTION_USD < ANCHORS["low_today_usd"], (
        f"prediction ${PREDICTION_USD} must sit between Dec 5 low "
        f"${ANCHORS['low_dec_5_usd']} and today's low "
        f"${ANCHORS['low_today_usd']}"
    )
    assert f"${PREDICTION_USD:.2f}" in CALL, (
        f"CALL text must contain the predicted price ${PREDICTION_USD:.2f}"
    )


def main() -> None:
    validate_consistency()
    text = CALL
    assert 1 <= len(text) <= 180, f"entry length {len(text)} out of gate"
    assert text.strip() == text and text.strip(), "entry must be non-blank"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
