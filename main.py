#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- make.fun entry.

Writes a single brutally honest sentence to entry.txt in the output
directory. Stdlib only; no network, no randomness, fully deterministic.
"""
import os

SENTENCE = "Most people aren't afraid of being judged, only of being judged accurately."

OUTPUT_FILE = "entry.txt"
MAX_CHARS = 200


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = SENTENCE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1-200 characters, got %d" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    path = os.path.join(out_dir, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify the written bytes round-trip exactly.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("entry.txt round-trip mismatch")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
