"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes the single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). Stdlib only.
"""

import os

LINE = "By Christmas 2027, AI agents with their own Coinbase wallets push Bitcoin past $300,000 while humans are still debating it."

def main():
    line = LINE.strip()
    assert "\n" not in line and 1 <= len(line) <= 180, "entry line out of bounds"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
