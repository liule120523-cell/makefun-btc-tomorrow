"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one exact BTC/USD close call for tomorrow: a single English
sentence of at most 160 characters.

Craft, from this bounty's judge brief plus the visible pattern of
similar finished one-line bounties (exact number up front, one
specific named catalyst, unambiguous direction, no hedging, no
filler): BTC was trading near $47,600 on Dec 12 after a sharp
multi-day drop, with daily R1 resistance at $47,560 and spot Bitcoin
ETFs taking in $145.8M. Drafts that stacked two catalysts (a
difficulty cut plus ETF flows) were cut, since the brief asks for
the single catalyst; a bearish draft leaning on crowded longs was
cut as a mood rather than a thesis. The kept line dates the call,
names the exact close, states the direction through the R1 level,
and pins it to the one flows figure that forces weekend shorts to
cover. Revision after the first local check: the call itself was
kept, since adding the difficulty cut as a second catalyst broke
the brief's single-catalyst rule and blurred the direction.
"""

import os
from pathlib import Path

MAX_CHARS = 160

CALL = (
    "BTC closes Dec 13 at $48,240, up through the $47,560 R1 level, "
    "as $145.8M of spot-ETF inflows force weekend shorts to cover."
)


def main() -> None:
    assert 1 <= len(CALL) <= MAX_CHARS, "call must be 1 to 160 characters"
    assert "\n" not in CALL, "call must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
