"""Fas 4: lägger till en avbockad rad sist i listan "Resten:" i PROGRESS.md."""
import sys
from pathlib import Path
p = Path(__file__).resolve().parents[2] / "PROGRESS.md"
s = p.read_text(encoding="utf-8")
i = s.index("\nResten:\n")
j = s.index("\n\n", i + 1)
s = s[:j] + "\n- [x] " + sys.argv[1] + s[j:]
p.write_text(s, encoding="utf-8")
print("bockat:", sys.argv[1][:80])
