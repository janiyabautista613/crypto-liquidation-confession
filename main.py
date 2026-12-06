"""Crypto Liquidation Confession: Funniest One-Liner.

Writes one painfully honest liquidation confession to entry.txt.
"""

import os

LINE = (
    "I went 50x long on a coin I couldn't even pronounce, "
    "got liquidated before my coffee cooled, "
    "then blamed the market for being rigged against me."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
