#!/usr/bin/env python3
"""Last Words at One Percent - make.fun entry.

Writes the single dying line of a phone battery at 1% to
/output/entry.txt. Fully deterministic: the same bytes on every run.
No input is read, no network is used, no randomness is involved.
"""

import os

LINE = "Tell the charger I waited all day, tell your 6:30 alarm I'm taking it with me, and tell those 43 open tabs they killed me for nothing."

# The gate requires /output/entry.txt to be UTF-8 text of 1 to 200
# characters, a single line and nothing else: one dying sentence that
# is petty about the charger, the morning alarm and the open tabs, so
# it reads as the battery speaking and lands as a joke to forward.
assert 1 <= len(LINE) <= 200 and "\n" not in LINE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
