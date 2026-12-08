"""Write the one-sentence entry to the output directory.

Reads the sentence from entry.txt next to this script and copies its exact
bytes to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when the
environment variable is unset), creating the directory if needed.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "entry.txt")
    try:
        with open(source_path, "rb") as source:
            sentence = source.read()
    except FileNotFoundError:
        print("missing entry source: %s (expected next to main.py)" % source_path, file=sys.stderr)
        return 1

    text = sentence.decode("utf-8")
    if "\n" in text or "\r" in text:
        print("entry must be a single sentence on one line, no line breaks", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 200 or not text.strip():
        print("entry must be 1-200 non-whitespace characters", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as target:
        target.write(sentence)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
