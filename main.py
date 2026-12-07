#!/usr/bin/env python3
"""The Friday Ship Lie-Off (make.fun): one line, the most convincing lie a
developer tells themselves right before shipping on a Friday.

The line is judged pairwise by an AI judge on how convincing the lie is,
how funny it is, how true it sounds in a tired shipper's own words, how
fresh the angle is, and how tight it lands inside 140 characters. The
rollback plan here is not a runbook, a flag or a revert script -- it is
the shipper, awake, laptop open, phone on loud. That is the lie.
"""

import os

LINE = (
    "Rollback plan: me, awake, laptop open, phone on loud. That's a plan."
)


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
