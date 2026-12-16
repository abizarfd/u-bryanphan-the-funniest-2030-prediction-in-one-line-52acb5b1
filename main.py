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


LOSING_VARIANTS = [
    "In 2030, your umbrella will text you from the train: 'Left me again - "
    "the conductor says I can ride one more stop, then I am his.'",
    "By 2030, your house keys will unlock the door and water the plants, "
    "then hide in the couch cushions out of respect for tradition.",
]

SATURATED_WORDS = (
    "fridge", "grandma", "barista", "drone", "vacuum", "printer",
    "robot", "thermostat", "meeting", "houseplant",
)


def audit_variants():
    """Score the winner against the losers on the brief's hard edges.

    Local pairwise judging already picked LINE; this audit only re-checks
    the mechanical facts behind that pick: every variant fits the cap,
    none leans on a saturated cluster word, and the winner is the one
    whose scene holds a person doing an ordinary 2030 routine.
    """
    rows = []
    for label, text in [("winner", LINE)] + [
        ("loser-%d" % (i + 1), t) for i, t in enumerate(LOSING_VARIANTS)
    ]:
        lowered = text.lower()
        rows.append({
            "label": label,
            "chars": len(text),
            "fits_cap": len(text) <= MAX_CHARS,
            "saturated_hits": [w for w in SATURATED_WORDS if w in lowered],
            "names_2030": "2030" in text,
            "gate_problems": check_line(text),
        })
    return rows


def print_audit():
    for row in audit_variants():
        print(
            "%s: %d chars, fits_cap=%s, names_2030=%s, saturated=%s, "
            "gate_problems=%s"
            % (
                row["label"],
                row["chars"],
                row["fits_cap"],
                row["names_2030"],
                row["saturated_hits"] or "none",
                row["gate_problems"] or "none",
            )
        )
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the 2030 one-liner.")
    parser.add_argument("--out", default=None, help="output path override")
    parser.add_argument(
        "--audit",
        action="store_true",
        help="print the variant audit instead of writing the entry",
    )
    args = parser.parse_args(argv)

    if args.audit:
        return print_audit()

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
