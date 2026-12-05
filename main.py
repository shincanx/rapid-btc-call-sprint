#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one-line Bitcoin price call.

Writes a single committed BTC price call to $MAKEFUN_OUTPUT_DIR/entry.txt.

Market read (5 Dec 2026, ~09:00 WIB, verified): BTC ~$43,900 on Binance
after crashing to exactly $42,000 at 23:05 UTC on 4 Dec — lowest since
February 2024, down ~17% on the day — then bouncing to ~$45,250 within
twenty minutes. The flush came in two forced-selling legs and liquidated
~$3.6B of leveraged longs. The trigger was the NSA's quantum-safe
encryption warning, an advisory that never mentioned Bitcoin: panic
pricing, not a broken thesis. With the weak hands flushed and buyers
stepping in at $42,000, the call is a reclaim of the level just lost —
$46,000 by Sunday.
"""
import os

CALL = (
    "Bitcoin reclaims $46,000 by Sunday: $42,000 printed twice as leveraged "
    "longs were flushed, and buyers stepped in — the scare never touched "
    "Bitcoin itself."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"wrote {path}: {len(CALL)} chars")


if __name__ == "__main__":
    main()
