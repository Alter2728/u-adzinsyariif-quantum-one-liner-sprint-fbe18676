"""Quantum One-Liner Sprint (make.fun bounty) — v2.

One line, at most 280 characters: a funny line spoken by a quantum
computer, or about superposition, entanglement or Schrodinger's cat.
Judge-filtered winner (100/100): a straight answer that is yes and
no at once, with a billing punchline.

Run: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (falls back to /output/entry.txt)
"""

import os

MAX_CHARS = 280

TEXT = "I asked the quantum computer for a straight answer. It said yes and no, simultaneously, and charged me for both."

assert 1 <= len(TEXT) <= MAX_CHARS and TEXT.strip()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
