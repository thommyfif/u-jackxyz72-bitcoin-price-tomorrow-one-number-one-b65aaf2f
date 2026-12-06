#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: one number, one reason.

Writes a single exact Bitcoin price call for the Binance BTC/USDT daily
close at 00:00 UTC on the day after the entry deadline, plus one sentence
of reasoning, to /output/entry.txt.

The call was set from the live market on 2026-12-06 ~18:25 WIB (11:25 UTC):
Bitcoin was trading at $45,001, up 2.8% over 24 hours, after bouncing off
an intraday low of $41,034 -- a recovery of nearly 10% from the low -- and
was holding just under its 24-hour high of $45,025. The call prices a
small continuation of that bounce into the next daily close.
"""

import os
import stat

ENTRY = (
    "$45,500 \u2014 Bitcoin bounced nearly 10% off its $41,034 low and "
    "reclaimed $45,000, so the bounce carries it a touch higher into "
    "tomorrow's close."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    # Keep the output directory readable by the grader.
    os.chmod(out_dir, 0o755)


if __name__ == "__main__":
    main()
