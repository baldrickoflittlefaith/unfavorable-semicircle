#!/usr/bin/env python3
"""The account's own count of its tweets, read from saved pages, against the numbers in the titles.
Run from the project folder:  python3 -B analysis/twitter-pages/counter.py > analysis/twitter-pages/counter.txt   (numpy, Pillow)
A clip that was posted and later lost raises the count. A clip that never went up does not. So the count tells the two apart, which the pauses between tweets cannot."""
import csv, datetime as dt, glob, html, json, re, zipfile
import xml.etree.ElementTree as ET
import numpy as np
from PIL import Image
W = "sources/web-finds/twitter-wayback/"; sec = lambda i: ((int(i) >> 22) + 1288834974657) / 1000; t = lambda i: f"{dt.datetime.fromtimestamp(sec(i), dt.timezone.utc):%Y-%m-%d %H:%M:%S}"
print("FIRST ACCOUNT, front page as saved: tweets counted, and the account's newest tweets")
C = {}
for f in ("20160328060001", "20160411083711", "20160606084210", "20160727083425", "20161208221434"):
    s = open(W + f + "_unfavorablesemi.html", encoding="utf-8", errors="replace").read(); C[f] = int(re.search(r"statuses_count&quot;:(\d+)", s)[1])
    P = [(int(i), re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", "", x))).split("http")[0].strip()) for i, x in re.findall(r'data-tweet-id="(\d+)".*?tweet-text[^>]*>(.*?)</p>', s, re.S)]
    P = [(t(i), re.sub("pic.twitter.*", "", x)) for i, x in P if re.match(r"(♐)?\s*(MUL|NIL|DEPTH) \d+", x)]; print(f"  {f}: {C[f]:,}; {P[:3]}")
v = list(C.values()); mul = [int(r["number"]) for r in csv.DictReader(open("transcripts/twitter/mul-values.csv", encoding="utf-8"))]; nil = re.sub(r"\s", "", open("transcripts/nil.txt", encoding="utf-8").read())
known = lambda a, b: sum(ch != "-" for ch in nil[a:b + 1])
a = sum(n > 1187 for n in mul); b = known(0, 1412); print(f"28 March to 11 April: counter +{v[1] - v[0]}. Saved MUL after 1187: {a}; 10 April series: 932; NIL 0 to 1412 in the transcript: {b}. Sum {a + 932 + b}. MUL numbers after 1187 that are not saved: {4096 - 1188 - a}; NIL numbers without a letter: {1413 - b}")
c = known(1413, 30661); print(f"11 April to 6 June: counter +{v[2] - v[1]}. NIL 1413 to 30661: {30661 - 1412} numbers, {c} with a letter")
im = np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGBA")); full = (im[..., 3] > 0).reshape(-1, 4).any(1)[:30001]
d1 = int(full[:28513].sum()); d2 = int(full[28154:].sum()); print(f"6 June to 27 July: counter +{v[3] - v[2]}. NIL 30662, 658427 and 574016: 3; DEPTH 0 to 28512 in the composite: {d1}; DEPTH 28153 posted again: 1. Sum {3 + d1 + 1}")
print(f"27 July to 8 December: counter +{v[4] - v[3]}. DEPTH 28154 to 30000 in the composite: {d2}. If posting had gone on at 28513: {int(full[28513:].sum())}")
print("\nLEE: the counter on 28 March, less EL (4,891 at most), RIA (624 at most), the saved CAB (1,009), the saved MUL up to 1187 and two other tweets:", v[0] - 4891 - 624 - 1009 - sum(n <= 1187 for n in mul) - 2, "; numbers 0 to 16383 are 16384")

print("\nSECOND ACCOUNT, saved tweets: number in the title, the account's count in the same file, count less number")
R = []
for f in glob.glob(W + "*unfavorablesemi_status*.json"):
    j = json.load(open(f)); m = re.match(r"♐(SECOND|STRAND) (\d+)", j["text"]); R.append((int(j["id_str"]), m[1], int(m[2]), j["user"]["statuses_count"]))
R.sort(); skips = {1: [82, 249, 623, 847], 2: [38, 48, 117, 218, 981, 1060, 1191, 1608, 1749, 1873]}
first = R[:7]; print("  first run:", [(r[2], r[3], r[3] - r[2]) for r in first])
for r in first: assert r[3] == 18 + r[2] + 1 - sum(k < r[2] for k in skips[1]), r
base = 18 + 927 - len(skips[1]); print(f"  18 tweets before (one text, 16 FMI, DDR DONE) + 927 numbers - {len(skips[1])} skipped = {base} at the end of the first run"); old = 0
for r in R[7:]:
    if r[1] != "SECOND": continue
    miss = base + r[2] + 1 - r[3]; want = sum(k < r[2] for k in skips[2])
    if miss != old: print(f"  second run, by number {r[2]}: {miss} numbers never counted; the community's list has {want} by there")
    old = miss
e = 5830; print(f"  count on 14 December 2017, after SECOND 4899: {e:,}. Second run {e - base} clips of 4900 numbers; both runs {e - 18}")
print("  STRAND:", [(r[2], r[3]) for r in R if r[1] == "STRAND"], "; count at the end 6,030 =", e, "+ 199 numbers - 1 skipped + REVI + the last tweet =", e + 198 + 2)

print("\nEL: the community's sheet of saved tweets")
z = zipfile.ZipFile("sources/web-finds/google-sheets/1ybo7GoWaon.xlsx"); q = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
ss = ["".join(x.text or "" for x in s.iter(q + "t")) for s in ET.fromstring(z.read("xl/sharedStrings.xml"))]; E = []
for r in ET.fromstring(z.read("xl/worksheets/sheet2.xml")).iter(q + "row"):
    c = [(ss[int(k.find(q + "v").text)] if k.get("t") == "s" else k.find(q + "v").text) for k in r if k.find(q + "v") is not None]
    if c and c[0].isdigit(): E.append((int(c[0]), int(c[1])))
E.sort(); n = np.array([x[0] for x in E]); s = np.array([sec(x[1]) for x in E]); g = np.diff(s); k = np.diff(n); u = np.median(g[k == 1]); print(f"  {len(E)} tweets, EL {n[0]} {t(E[0][1])} to EL {n[-1]} {t(E[-1][1])} UTC; out of order {(g < 0).sum()}; median {u:.1f} s from one number to the next")
print("  pause divided by the distance in number, for the numbers saved on both sides of a gap of 1, 2, 3 or 4 missing ones:", [(j, int((k == j + 1).sum()), round(float(np.median(g[k == j + 1] / (j + 1))), 1)) for j in (1, 2, 3, 4)])
