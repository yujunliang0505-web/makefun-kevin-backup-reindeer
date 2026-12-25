#!/usr/bin/env python3
"""Naming Santa's backup reindeer in one line."""

from pathlib import Path

LINE = (
    "Santa's backup reindeer is Kevin: he can't fly, but he "
    "brought jumper cables, a headlamp, and a printed map."
)
GATE = 160  # competition gate: entry.txt must be 1..160 characters


def main():
    if not 1 <= len(LINE) <= GATE:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1..{GATE}")
    for spot in (Path("/output"), Path(__file__).resolve().parent / "output"):
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({len(LINE)} chars): {LINE}")
        return
    raise SystemExit("no folder would accept the entry")


if __name__ == "__main__":
    main()
