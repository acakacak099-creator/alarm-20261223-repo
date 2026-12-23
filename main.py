#!/usr/bin/env python3
"""Alarm Clock Excuse — make.fun bounty entry.

Writes one line (<=160 chars): the alarm clock's excuse for not
waking you, in the alarm clock's own guilty voice.
"""

import os

LINE = (
    "Sorry. You hit my snooze button 214 mornings straight, so today "
    "I hit it on myself first — nine minutes felt so good I took two hours."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
