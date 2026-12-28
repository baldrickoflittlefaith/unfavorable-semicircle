"""Draws match.png from analysis/locus-cef/place.txt (public file, one place) and share.txt (official build, any place): python3 -B analysis/locus-page/v2/match.py   from the project folder"""
import re, sys; sys.path.insert(0, "analysis/shorter-pages"); from kit import sheet, font, INK, DIM, BLUE, ORANGE
D = "analysis/locus-cef/"; own = {int(a): float(b) for a, b in re.findall(r"LOCUS +(\d+) at .*?256: ([\d.]+)", open(D + "place.txt").read())}
part = open(D + "share.txt").read().split("official 3.2623.1396")[1]; off = {int(a): float(b) for a, b in re.findall(r"F(\d+)\.bin .*?= ([\d.]+);", part)}
name = {3: "3 and 10", 1: "1", 15: "15", 12: "7 and 12", 8: "8", 0: "0 and 5", 13: "13", 4: "4", 9: "9 and 11"}; im, d = sheet(860); t = lambda x, y, s, c=INK, a="lm": d.text((x, y), s, font=font(34), fill=c, anchor=a)
t(18, 36, "Blocks that match, % of each soundtrack"); d.rectangle([18, 78, 46, 106], fill=BLUE); t(58, 92, "Epic's file, at one place"); d.rectangle([500, 78, 528, 106], fill=ORANGE); t(540, 92, "Official build, anywhere")
for i, (n, s) in enumerate(name.items()):
    y = 160 + 78 * i; t(205, y, s, a="rm"); w = 640
    for k, (v, c) in enumerate(((own[n], BLUE), (off[n], ORANGE))): d.rectangle([225, y - 26 + 28 * k, 225 + w * v, y - 2 + 28 * k], fill=c)
    t(985, y - 14, f"{own[n] * 100:.1f}", BLUE, "rm"), t(225 + w * off[n] + 14, y + 16, f"{off[n] * 100:.1f}", ORANGE)
im.save("analysis/locus-page/v2/match.png", optimize=True)
