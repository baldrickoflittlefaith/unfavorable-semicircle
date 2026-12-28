"""Counts the cases in the table on the page audio-composites, and compares them with the large table of all soundtracks (analysis/soundtracks-page/table.html). Run from the project folder: python3 -B analysis/audio-lists/count_cases.py"""
import re
s = open("wiki/pages/sound/audio-composites.md", encoding="utf-8").read().split("## Known cases")[1]; rows = [l for l in s.split("Entries that only repeat")[0].split("\n") if l.startswith("|")][2:]
N = ["RELOCK", "LOCK", "Season 15", "BRINE", "BRILL 49999", "HARVEST", "SLIM", "LOCUS", "HULL", "BROAD", "GOLDEN", "HOLDOUT", "⊕BELT", "⊕RATE", "⊕BROTHER", "FORM", "FEND", "FOND", "MAX TEND", "CLEAN", "DUAL", "CRIMP", "CULLET", "QUOT"]
TEXT = {"FEND", "FOND", "MAX TEND", "CLEAN", "DUAL", "CRIMP", "CULLET", "QUOT"}; got = {}; last = None
for r in rows:
    v = re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]", r"\1", r).split("|")[1]; found = [n for n in N if re.search(r"(?<![A-Z*])" + re.escape(n), v)] or [last]; last = found[0]
    for n in found: got.setdefault(n, []).append(v.strip())
print("rows", len(rows), "| cases", len(got), "| of these text", len(TEXT & set(got)), "| other files", len(set(got) - TEXT), "| missing", set(N) - set(got))
c = open("analysis/soundtracks-page/counts.txt", encoding="utf-8").read(); print("overview:", *[l.strip()[:60] for l in c.split("\n") if re.match(r"\s*(Computer file|Text)\b", l)], sep="\n  ")
print("20 entries with a computer file + 11 with text - HOLDOUT and RESET STRANGE YD (in both) - second entry of FEND - second entry of season 15 =", 20 + 11 - 2 - 1 - 1, "= 24 cases + 3 repeats (ROOT, ten numbered videos, RESET STRANGE YD)")
