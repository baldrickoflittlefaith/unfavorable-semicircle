#!/usr/bin/env python3
"""How many videos there were, how many are known to have been online, how many are held and how many are lost, for each account.

    nice python3 -B analysis/one-story/totals.py > analysis/one-story/totals.txt        (from the project folder; numpy, Pillow)

Input: viewer/timeline/uploads.json and uploads.bin, the data behind the timeline viewer. The sources for "never seen online" are named beside each series below.
  issued   every number from 0 to the highest known one, and every single video. This is what the viewer draws.
  absent   numbers for which nothing shows that the video was ever online: most likely failed uploads.
  online   issued less absent.
  held     saved as a separate file here, plus clips that survive only inside a joined video or as somebody's copy.
  lost     online less held."""
import csv, json, re, sys
import numpy as np
from PIL import Image
S = json.load(open("viewer/timeline/uploads.json")); by = {s["id"]: s for s in S}
absent, joined, note = {}, {}, {}
# First channel: the page of the community's database saved on 26 February 2016 counts 88,282 videos on the channel.
first = sum(s["n"] for s in S if s["lane"] == "first"); absent["brill"] = first - 88282; note["brill"] = "all numbers of the channel less the 88,282 videos counted on 26 February 2016"
# Twitter, first account
nil = re.sub(r"\s", "", open("transcripts/nil.txt", encoding="utf-8").read()); saved = {int(r["number"]) for r in csv.DictReader(open("transcripts/twitter/nil.csv", encoding="utf-8"))}
absent["nil"] = sum(c == "-" and i not in saved for i, c in enumerate(nil[:30663])); note["nil"] = "no letter in the community's transcript, and not held"
im = np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGBA")); full = (im[..., 3] > 0).reshape(-1, 4).any(1)[:30001]
absent["depth"] = 30001 - int(full.sum()); note["depth"] = "no pixel in tomasfra's composite"
absent["mul"] = by["mul"]["n"] - by["mul"]["held"]; absent["cab"] = by["cab"]["n"] - by["cab"]["held"]; note["mul"] = note["cab"] = "not saved by the community, which saved the rest"
absent["point"] = 5819 - 5804; note["point"] = "Tomas F's list of the ten periods has 5,804 tweets"
joined["depth"] = 6621; assert int(full[:6710].sum()) == 6621, int(full[:6710].sum())   # the joined video runs from 0 to 6709
# Twitter, second account: the account's own count of its tweets, analysis/twitter-pages/counter.txt
absent["second"], absent["second-ii"], absent["strand"] = 4, 11, 1; joined["second-ii"], joined["strand"] = 5, 2
LANES = ["first", "second", "twitter", "stabilitory-newing", "ot", "twitter2", "third"]
print(f"{'account':20}{'issued':>9}{'absent':>8}{'online':>9}{'separate':>10}{'joined/copy':>12}{'held':>9}{'lost':>8}"); T = np.zeros(7, int); accepted = np.zeros(7, int)
def row(ss):
    n, a, h, j = (sum(f(s) for s in ss) for f in (lambda s: s["n"], lambda s: absent.get(s["id"], 0), lambda s: s["held"], lambda s: joined.get(s["id"], 0)))
    return np.array([n, a, n - a, h, j, h + j, n - a - h - j])
show = lambda name, r: print(f"{name:20}{r[0]:9,}{r[1]:8,}{r[2]:9,}{r[3]:10,}{r[4]:12,}{r[5]:9,}{r[6]:8,}")
for l in LANES:
    r = row([s for s in S if s["lane"] == l]); T += r; accepted += r if l not in ("twitter2", "third") else 0; show(l, r)
show("accepted, with ot", accepted); show("all", T)
print("\nseries with numbers absent or videos lost"); 
for s in S:
    r = row([s])
    if r[1] or r[6]: show(s["id"], r); print("   ", note.get(s["id"], "")) if s["id"] in note else None
print("\nCROSS-CHECK 1, Twitter, first account. Its own count was 89,039 on 8 December 2016, and POINT added 5,804:", 89039 + 5804, "tweets in all. That includes tweets without a clip and numbers posted twice.")
o = [s for s in S if s["lane"] == "twitter"]; r = row(o); print("  clips counted here:", r[2], "; repeats known: 359 numbers of DEPTH from 28154, and 28153 once; the rest,", 94843 - r[2] - 360, "tweets, is LEE's repeated numbers, the texts, one clip posted under a wrong title, the unnamed clips of 13 March 2016 and the clips online that nobody noted (108 at most in MUL, NIL and DEPTH: 3 + 62 + 47 + 1 in counter.txt, less the five NIL clips held that the transcript leaves blank)")
print("CROSS-CHECK 2, Twitter, second account: 6,030 tweets less two texts =", 6028, "; counted here", row([s for s in S if s["lane"] == "twitter2"])[2])
voice = {"original series": (45182, 45182), "BRILL": (40010 + 101, 29259)} | {k: (by[k]["n"] - absent.get(k, 0), by[k]["held"]) for k in ("el", "ria", "lee", "april-10", "nil", "point")}
print("CLIPS OF THE USUAL VOICE saying one character, posted and held (original series: transcripts, 45,182 clips):", voice, "together", tuple(f"{sum(x):,}" for x in zip(*voice.values())))
clips = sum(w["runs"] and sum(x[1] for x in w["runs"]) for w in json.load(open("viewer/timeline/wall.json")))
print("CLIP WALL:", f"{clips:,} short clips;", f"{T[3] - clips:,} other videos held, together {T[3]:,}")
long_ = [s for s in S if not s.get("clips")]; print("  other videos:", {l: sum(s["held"] for s in long_ if s["lane"] == l) for l in LANES}, "with the unclipped:", sum(s["held"] for s in long_))
print("BRILL:", by["brill"]["held"], "on the first channel (29,158 from the download, 1 copy) +", by["brill-50000"]["held"], "of 50000 to 50099 + the short 49999 =", by["brill"]["held"] + by["brill-50000"]["held"] + 1)
