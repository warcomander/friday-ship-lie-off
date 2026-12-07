#!/usr/bin/env python3
"""Friday Ship Lie-Off entry.

Writes one single-line lie — the excuse a developer tells themselves
right before shipping on a Friday — into entry.txt. The text is fixed
and deterministic: the same bytes come out on every run, with no
trailing newline, so the output always satisfies the 1-140 character
single-line gate for the make.fun bounty.
"""
import argparse
import os

TEXT = "Weekend traffic drops 90%. The remaining 10% are power users, and power users love surprises. Probably."


def pick_out_dir(cli_value):
    if cli_value:
        return cli_value
    env_value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_value:
        return env_value
    return "/output"


def main():
    if not 1 <= len(TEXT) <= 140:
        raise ValueError("entry text must be 1-140 characters, got %d" % len(TEXT))
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", default=None)
    args = parser.parse_args()
    out_dir = pick_out_dir(args.out_dir)
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    if os.path.getsize(target) == 0:
        raise RuntimeError("entry.txt is empty after writing")


if __name__ == "__main__":
    main()
