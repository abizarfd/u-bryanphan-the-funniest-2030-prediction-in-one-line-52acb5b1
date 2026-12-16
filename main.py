#!/usr/bin/env python3
"""Lunch Trade, 2030.

Writes one funny, realistic, wholesome one-line prediction about the
world in 2030 to /output/entry.txt (gate: UTF-8, 1 to 160 characters).

The line was picked by local pairwise judging of three variants against
the published judge brief (on-subject, wit, believability, wholesomeness,
punch). Saturated clusters in the field -- fridge, grandma, robot barista,
drone, vacuum, printer, group chat, meetings -- were avoided on purpose;
the scene is a school cafeteria, where QR-code snack trading is a small,
believable step from 2026 and homemade cookies still win.
"""

import argparse
import os
import sys

LINE = (
    "In 2030, kids will trade lunch snacks by QR code, but the kid with "
    "homemade cookies will still run the entire cafeteria economy."
)

MAX_CHARS = 160
DEFAULT_OUT = "/output/entry.txt"


def check_line(text):
    """Return a list of gate problems with text; empty means it passes."""
    problems = []
    if not text.strip():
        problems.append("line is only white space")
    if len(text) > MAX_CHARS:
        problems.append("line is %d chars, over the %d cap" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        problems.append("line must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("line is not encodable as UTF-8")
    return problems


def resolve_out(cli_out):
    """CLI --out wins, then OUTPUT_PATH, then the gate's fixed path."""
    if cli_out:
        return cli_out
    env_out = os.environ.get("OUTPUT_PATH")
    if env_out:
        return env_out
    return DEFAULT_OUT


def write_entry(path, text):
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the 2030 one-liner.")
    parser.add_argument("--out", default=None, help="output path override")
    args = parser.parse_args(argv)

    problems = check_line(LINE)
    if problems:
        for problem in problems:
            print("gate problem: " + problem, file=sys.stderr)
        return 1

    path = write_entry(resolve_out(args.out), LINE)
    print("wrote %d chars to %s" % (len(LINE), path))
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
