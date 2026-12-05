"""Write one line in the voice of a rice cooker that has watched the
kitchen for years and finally gets to speak.

Reads no input, uses no network. Writes the line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

LINE = (
    "Twelve years on this counter, and you still measure the water "
    "with your finger like it's a prayer. It's a guess. "
    "It's always been a guess."
)


def main() -> None:
    text = LINE.strip() + "\n"
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"line is {len(text)} chars, must be 1-140")
    if not text.strip():
        raise SystemExit("line is only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
