#!/usr/bin/env python3
"""Three-Word Outage Alert: emits the pager line."""
import os

ALERT = (
    "Tuesday Did It (the deploy was Monday, but Tuesday has no alibi "
    "and the pager agrees)"
)


def page_team() -> None:
    assert len(ALERT) <= 140  # gate: at most 140 characters
    channel = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(channel, exist_ok=True)
    alert_file = os.path.join(channel, "entry.txt")
    with open(alert_file, "w", encoding="utf-8") as pager:
        pager.write(ALERT + "\n")


if __name__ == "__main__":
    page_team()
