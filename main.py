#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character BTC/USD forecast for 21:00 WIB
(14:00 UTC) on 5 December 2026 to /output/entry.txt.

The call: after the 3 December quantum-scare flush cut BTC about 12%
to ~$52,700 and liquidated $2.6B of longs, the $51,000 low held and
dip buyers stepped in. A relief bounce to just under the $55,000 shelf
gives $54,200, capped by $59,000 broken support; the call is wrong if
$51,000 breaks. Standard library only; fully deterministic.
"""

import os

FORECAST = (
    "Bitcoin: $54,200 at 21:00 WIB (14:00 UTC) Dec 5. "
    "The quantum-scare flush cut BTC 12% to ~$52,700, liquidating "
    "$2.6B of longs, but the $51,000 low held; relief bounce to "
    "just under the $55,000 shelf gives $54,200, capped by "
    "$59,000 broken support. Wrong if $51,000 breaks."
)

MAX_CHARS = 280


def check(text):
    """Gate: UTF-8, 1-280 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("forecast is not text")
    text.encode("utf-8")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "forecast is %d characters, must be 1-%d" % (len(text), MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("forecast is only whitespace")
    return text


def main():
    text = check(FORECAST)
    # Primary write: /output/entry.txt, fatal if it fails.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Best-effort local copy only; never fatal (grader mounts read-only).
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w",
                  encoding="utf-8", newline="") as f:
            f.write(text)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
