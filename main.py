"""One emoji for your wallet today.

Writes exactly one emoji to /output/entry.txt and nothing else:
no words, no letters, no numbers, no punctuation, no second emoji.

The pick is U+1FAE0 MELTING FACE. A smiling face melting away is
the wallet today: the money is dissolving and you are smiling
through it anyway. Every trader reads it at a glance, it is funny
because the face stays cheerful while it falls apart, and it is
painfully accurate for a wallet that is quietly draining.
"""

import os

EMOJI = "\U0001FAE0"  # 🫠 MELTING FACE, a single code point

OUT = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    if len(EMOJI) != 1:
        raise SystemExit("emoji must be exactly one character")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    with open(OUT, encoding="utf-8") as f:
        written = f.read()
    if written != EMOJI:
        raise SystemExit("output does not match the chosen emoji")
    if not 1 <= len(written) <= 280 or written.isspace():
        raise SystemExit("output fails the 1-280 character gate")
    print(written)


if __name__ == "__main__":
    main()
