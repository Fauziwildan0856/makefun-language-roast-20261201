import os
import sys

ENTRY = (
    "Rust's borrow checker is the only compiler that rejects your code, "
    "then makes you apologize to your own variable for borrowing it from yourself."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Read-back verification: UTF-8, 1-160 characters, not whitespace-only.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    if not (1 <= len(text) <= 160):
        print(f"entry length {len(text)} out of range 1-160", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is whitespace-only", file=sys.stderr)
        return 1
    print(f"wrote {path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
