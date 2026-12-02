"""Where the GPS Finally Gives Up.

Writes one short line to /output/entry.txt, spoken by the GPS
device itself at the exact moment it stops trying to place you.
The line opens with the device's most iconic announcement, then
turns: it begs you not to check, and confesses it picked a random
field an hour ago and has been steering you there ever since, so
it could stop pretending this was ever a route. The giving up is
an act of quiet betrayal, not a caption about a device.
Deterministic: the same text is written on every run.
"""

from pathlib import Path

LINE = "You have arrived at your destination. Please do not check. I picked this field an hour ago and have been steering us here ever since, so I could stop pretending this was a route."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "line must not be blank"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {out}")


if __name__ == "__main__":
    main()
