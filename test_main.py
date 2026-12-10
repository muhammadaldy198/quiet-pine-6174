# SPDX-License-Identifier: MIT
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from main import ENTRY_TEXT

def test_gate():
    assert 1 <= len(ENTRY_TEXT) <= 160
    assert ENTRY_TEXT.strip()
    assert ENTRY_TEXT.endswith(", stapled.")
    assert "divorce decree" in ENTRY_TEXT
    assert ENTRY_TEXT.lower().count("tender") >= 2
    assert len(ENTRY_TEXT.encode("utf-8")) == len(ENTRY_TEXT)

if __name__ == "__main__":
    test_gate()
    print("ok", len(ENTRY_TEXT), len(ENTRY_TEXT.encode("utf-8")))
