"""Wi-Fi Password Punchline Sprint.

Writes one comedy line about Wi-Fi passwords -- 99 characters --
to /output/entry.txt.

The grader runs this as `python3 -P -s /bot/main.py` with an empty writable
/output (or $MAKEFUN_OUTPUT_DIR). It writes exactly one line, UTF-8,
no trailing newline, so the file holds 99 characters (1-140 required).

Joke in one line: the Wi-Fi password is the owner's ex's name, so every
guest who asks to log on makes the owner say the ex's name out loud.
The turn is the password itself forcing an awkward confession, again
and again, at the front door.
"""

import os

LINE = "Our Wi-Fi password is my ex's name, so I have to say it out loud every time a guest asks to log on."

# Gate is 1-140 chars; fail loudly instead of submitting a too-long line.
assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, gate is 1-140"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
