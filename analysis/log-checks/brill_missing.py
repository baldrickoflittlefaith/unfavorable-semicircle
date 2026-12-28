#!/usr/bin/env python3
"""Which BRILL numbers from 0 to 29273 are missing from an archive.org file listing?
7z l -ba ARCHIVE | python3 -I analysis/log-checks/brill_missing.py"""
import csv, re, sys
from pathlib import Path
have = {int(n) for n in re.findall(r"♐BRILL (\d+)-", sys.stdin.buffer.read().decode("utf-8", "replace"))}
gone = [i for i in range(29274) if i not in have]
ours = {int(r["number"]) for r in csv.DictReader(open(Path(__file__).resolve().parents[1] / "videos.csv", encoding="utf-8")) if r["series"] == "brill"}
print("in the listing", len([i for i in have if i < 29274]), "| missing", len(gone), "| same as the ones we lack:", gone == [i for i in range(29274) if i not in ours])
print(*gone)
