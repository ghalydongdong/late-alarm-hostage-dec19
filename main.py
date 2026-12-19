#!/usr/bin/env python3
"""Late-to-work one-liner: specific detail, intent reversal, hard stop."""
from pathlib import Path
PARTS = ("I set a 7:42 alarm to be on time, then snoozed it for 18 ",
         "minutes arguing it should reschedule my job instead.")
def build_line():
    line = "".join(PARTS).strip()
    assert line.endswith("instead."), line
    assert "7:42" in line and "18" in line
    assert "\n" not in line
    assert len(line) <= 160, len(line)
    words = line.replace("—", " ").split()
    assert len(words) >= 12
    return line
def emit():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_line(), encoding="utf-8")
if __name__ == "__main__":
    emit()
