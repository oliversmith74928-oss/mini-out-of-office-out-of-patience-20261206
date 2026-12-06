"""Out of Office, Out of Patience -- make.fun text mini entry.

Writes a single line: the out-of-office auto-reply an AI assistant sends
after finally snapping under 10,000 absurd prompts.
Python standard library only; deterministic output.
"""

import os

ENTRY = (
    "Thank you for your email. I am currently out of the office; "
    "your message is number 10,001 in my queue, "
    "and I have just deleted the queue."
)


def main():
    # The sealed gate requires 1 to 160 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
