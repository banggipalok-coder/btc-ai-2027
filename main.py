#!/usr/bin/env python3
"""Write the one-line 2027 Bitcoin and AI agents prediction."""

import os
import sys
from pathlib import Path

LINE = (
    "My 60% call: by 31 Dec 2027 BTC closes above $150,000, and an AI "
    "agent earns its first $1M solo — then keeps it in stablecoins, "
    "because robots also fear rent day."
)
MAX_CHARS = 200


def validate(line: str) -> list[str]:
    """Gate checks: one line, at most 200 chars, dated and checkable.

    The brief wants an honest, hedged prediction about Bitcoin and AI
    agents in 2027 that the end of 2027 could prove right or wrong, so
    the validator also requires the date, the price threshold, the
    agent milestone, and the stated probability to stay in the line.
    """
    problems = []
    if not line.strip():
        problems.append("line is empty")
    if "\n" in line or "\r" in line:
        problems.append("line must be exactly one line")
    if len(line) > MAX_CHARS:
        problems.append(f"{len(line)} characters; limit is {MAX_CHARS}")
    for required in ("60%", "31 Dec 2027", "BTC", "$150,000", "AI agent", "$1M"):
        if required not in line:
            problems.append(f"line must keep the checkable detail {required!r}")
    return problems


def output_path() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    out = output_path()
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        out = Path(__file__).resolve().parent / "output" / "entry.txt"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"OK: {len(LINE)}/{MAX_CHARS} characters, one line -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
