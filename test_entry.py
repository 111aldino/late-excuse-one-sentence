"""Check /output/entry.txt meets the gate: UTF-8, 1-199 chars, one line."""

import os


def load():
    for path in ("/output/entry.txt", "./output/entry.txt"):
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                return f.read()
    raise FileNotFoundError("entry.txt not found in /output or ./output")


def main():
    text = load()
    assert text.strip(), "entry is empty or whitespace only"
    assert 1 <= len(text) <= 199, f"length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    print(f"PASS {len(text)} chars: {text}")


if __name__ == "__main__":
    main()
