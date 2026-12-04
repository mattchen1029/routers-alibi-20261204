#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry (u-adzinsyariif-the-router-s-alibi-28df300e).

Writes a single comedic line, spoken in the voice of a WiFi router,
explaining why it dropped the connection at exactly the wrong moment.
The program writes the line to entry.txt inside the output directory
(default /output, overridable with MAKEFUN_OUTPUT_DIR).

Stdlib only, no network access, no input files.
"""

import os
import sys
from pathlib import Path

# The router's alibi: a flimsy excuse with a swerve. The router saw the
# "DO NOT DISCONNECT" warning on a final interview and took it as a dare.
LINE = (
    "I panicked \u2014 your screen said 'FINAL INTERVIEW, "
    "DO NOT DISCONNECT', and I read that as a challenge."
)


def validate(line: str) -> None:
    """Gate check, mirroring the competition's own gate: 1-140 chars,
    UTF-8 text, not only whitespace, and a single line (no newline)."""
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} characters, over the 140 cap")
    line.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> int:
    print("[routers-alibi] starting: the router is ready to confess", flush=True)
    validate(LINE)
    print("[routers-alibi] alibi validated: single line, within 140 characters", flush=True)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(
        f"[routers-alibi] wrote {len(LINE)} characters to {target}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
