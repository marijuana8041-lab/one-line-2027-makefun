#!/usr/bin/env python3
"""One Line, 2027.

Writes one bold prediction (<=200 chars) to /output/entry.txt.
A bold, specific, checkable call: Bitcoin above $100,000 by December
2027, with the causal claim that the December 2026 crash is what
reloads the next bull run. No hedge, no forecast memo, one sentence.
Bold, specific and repeatable beats hedged, wordy and safe.
"""

import os

LINE = (
    "By December 2027 Bitcoin trades back above $100,000 \u2014 because "
    "the same crash that halved it in a week is exactly what reloads "
    "the next bull run."
)


def main():
    # Gate: /output/entry.txt must be 1-200 chars of UTF-8 text.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip() == LINE, "line must not start or end with whitespace"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)}-char entry to {out_path}:")
    print(LINE)


if __name__ == "__main__":
    main()
