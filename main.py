#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast for the next day to /output/entry.txt.

The entry is a single deterministic text: a clear price call, the causal
mechanism behind it, and a precise, checkable invalidation level. It uses
only the Python standard library, reads nothing from the network or the
environment, and writes exactly one file.

Market levels in the text are grounded in 2026-12-06 public data: spot
~$1,390 (Binance/CoinGlass), the Dec 4 flush from $1,627 to $1,300,
~$600M of long liquidations, ~$70M of US spot-ETF outflows on Dec 4, the
$1,312 pivot reclaimed and held, and the $13M short-liquidation cluster
at $1,495 (Hyperliquid positioning data).
"""

import os

ENTRY_TEXT = (
    "Call: ETH bounces to $1,480 tomorrow, from ~$1,390. "
    "The Dec 4 flush ($1,627 to $1,300) was a leveraged-long liquidation "
    "cascade, not fresh fundamental selling: $600M of longs were wiped "
    "while ETF outflows were only $70M, and price has already reclaimed "
    "the $1,312 pivot and held it. "
    "With longs flushed, the nearest fuel sits above: a $13M cluster of "
    "short liquidations at $1,495 pulls price up as shorts cover into "
    "strength. "
    "Invalidation: a daily close below $1,312 \u2014 that would mean the "
    "pivot reclaim failed and sellers, not squeezes, control the tape."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters,
# not only white space.
MIN_CHARS = 1
MAX_CHARS = 600


def main() -> None:
    text = ENTRY_TEXT
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry is %d characters, outside the 1-600 gate" % len(text)
        )
    if not text.strip():
        raise SystemExit("entry is only white space")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader collects the output as another user: leave it readable.
    os.chmod(out_path, 0o644)
    # Read the file back and confirm the gate still holds on disk.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("entry on disk does not match the entry text")
    if not (MIN_CHARS <= len(written) <= MAX_CHARS):
        raise SystemExit(
            "entry on disk is %d characters, outside the 1-600 gate"
            % len(written)
        )
    print("wrote %s (%d characters)" % (out_path, len(written)))


if __name__ == "__main__":
    main()
