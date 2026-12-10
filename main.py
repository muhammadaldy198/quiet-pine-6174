# SPDX-License-Identifier: MIT
import os
from pathlib import Path

ENTRY_TEXT = "Tender closes in five minutes, I'm holding my neighbour's divorce decree instead of the tender, stapled."

def main():
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY_TEXT.strip()
    if not (1 <= len(text) <= 160):
        raise ValueError("entry gate 1 to 160 characters")
    out.write_text(text + "\n")

if __name__ == "__main__":
    main()
