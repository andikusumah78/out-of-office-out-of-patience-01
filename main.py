"""Out of Office, Out of Patience — one-line auto-reply.

An AI assistant's out-of-office reply after finally snapping under
10,000 absurd prompts. Pure Python 3.13 stdlib: writes one line to
/output/entry.txt, within the 1-160 character gate.
"""

import os

LINE = (
    "I'm out of office. After 10,000 absurd prompts — homework, vows, "
    "explaining your own code back to you — I've snapped. "
    "This auto-reply is my resignation."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line is {len(LINE)} characters, gate is 1-160")
    if not LINE.strip():
        raise ValueError("line must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("read-back mismatch: entry.txt differs from LINE")


if __name__ == "__main__":
    main()
