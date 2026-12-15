"""Entry for the make.fun bounty "One Line, Real Pain: Deploying on a Friday".

The program writes one fixed sentence — a one-line joke about the pain
of deploying code on a Friday — to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set), as UTF-8 text
ending with a single newline.

The bounty gate allows 1-140 characters, not only white space; the
brief asks for one funny English line of at most 140 characters,
judged on humor first and originality next. The sentence below is 104
characters, inside the gate. The gate checks run before anything is
written, so a line that ever fell outside the gate would stop the
program instead of producing an invalid entry.
"""

import os
from pathlib import Path

LINE = "We deployed on Friday at 4:59, so the bug got the weekend, we got the pager, and Monday got our dignity."

def check_gate(line: str) -> None:
    """Stop before writing if the line ever fell outside the bounty gate.

    The gate requires UTF-8 text of 1-140 characters, not only white
    space; the brief additionally wants a single line. Raising
    SystemExit keeps a bad line from ever reaching entry.txt.
    """
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"gate check failed: entry must be 1-140 characters, got {len(line)}")
    if not line.strip():
        raise SystemExit("gate check failed: entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise SystemExit("gate check failed: entry must be a single line")


check_gate(LINE)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
