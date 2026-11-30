"""make.fun one-liner entry.

Writes the entry text to entry.txt with no trailing newline.
Python 3.13, standard library only, no network, fully deterministic.
"""

import os

TEXT = "I finished at 3am, fell asleep on the keyboard, and woke up to a 40-page report that just says 'kkkkkkkkkk'."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    if not 1 <= len(TEXT) <= 120:
        raise ValueError("TEXT must be between 1 and 120 characters")
    if TEXT.endswith("\n"):
        raise ValueError("TEXT must not end with a newline")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == TEXT, "entry.txt is not byte-identical to TEXT"
    print(f"Wrote {len(TEXT.encode('utf-8'))} bytes to {output_path}")


if __name__ == "__main__":
    main()
