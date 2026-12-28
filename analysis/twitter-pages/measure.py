#!/usr/bin/env python3
"""Counts, times, row lengths and file facts of the Twitter series, for the pages in wiki/pages/twitter/.
Run from the project folder, with numpy and ffmpeg:  python3 -B analysis/twitter-pages/measure.py > analysis/twitter-pages/measure.txt
Reads the saved clips' colours (analysis/blends/data), the tables in transcripts/twitter, the saved videos and the saved pages. Changes nothing."""
import csv, datetime as dt, glob, json, re, subprocess
import numpy as np
SAVED = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/"
utc = lambda i: dt.datetime.fromtimestamp(((int(i) >> 22) + 1288834974657) / 1000, dt.timezone.utc)

def likeness(a, lags):
    """a: places x channels, NaN where no clip is held. Correlation of all held pairs so many places apart, mean of the channels that vary."""
    out = {}
    for w in lags:
        x, y = a[w:], a[:-w]; ok = ~np.isnan(x[:, 0]) & ~np.isnan(y[:, 0])
        if ok.sum() < 30: continue
        x, y = x[ok], y[ok]; c = [np.corrcoef(x[:, k], y[:, k])[0, 1] for k in range(a.shape[1]) if x[:, k].std() > .5 and y[:, k].std() > .5]
        out[w] = (float(np.mean(c)), int(ok.sum()))
    return out
def report(name, a, hi, at=()):
    s = likeness(a, range(2, hi)); v = np.array([t[0] for t in s.values()]); top = sorted(s, key=lambda w: -s[w][0])[:6]
    print(f"  {name}: row lengths 2 to {hi - 1}; median likeness {np.median(v):.3f}, 99th percentile {np.percentile(v, 99):.3f}; best", ", ".join(f"{w} ({s[w][0]:.3f}, {s[w][1]} pairs)" for w in top))
    if at: print("     at", ", ".join(f"{w}: {s[w][0]:.3f}" for w in at if w in s))

print("1. Clip series: how many are held, and the row length that makes neighbouring rows most alike (1 = identical, 0 = unrelated)")
for key, total in (("EL", 4891), ("RIA", 624), ("LEE", 16384), ("CAB", 1024), ("MUL", 4096), ("NIL", 30663)):
    z = np.load(f"analysis/blends/data/clips-{key}.npz"); n = np.array([int(re.match(rf"♐{key} (\d+)", s)[1]) for s in z["stem"]])
    a = np.full((total, 3), np.nan); a[n] = z["whole"]
    held = np.zeros(total, bool); held[n] = 1
    run = max(((m.start(), m.end() - 1) for m in re.finditer("1+", "".join("1" if h else "0" for h in held))), key=lambda t: t[1] - t[0])
    print(f"{key}: {len(n)} files, {len(set(n))} numbers, {n.min()} to {n.max()}; of {total} places {held.sum()} held ({held.mean():.1%}); longest unbroken stretch {run[0]} to {run[1]}")
    lum = a[:, :1]; report("lightness", lum, 400 if key != "NIL" else 1100, {"EL": (69, 70, 71, 140), "RIA": (24, 25, 26, 50), "LEE": (127, 128, 129, 256), "CAB": (31, 32, 33), "MUL": (63, 64, 65), "NIL": (999, 1000, 1001)}[key])

print("\n2. CAB and MUL: posting times from the tweet numbers, which are in the file names")
for key, total in (("cab", 1024), ("mul", 4096)):
    r = sorted((int(d["number"]), int(d["tweet_id"])) for d in csv.DictReader(open(f"transcripts/twitter/{key}-values.csv", encoding="utf-8")))
    n = np.array([x[0] for x in r]); t = np.array([(x[1] >> 22) / 1000 for x in r]); g = np.diff(t); k = np.diff(n); u = np.median(g[k == 1])
    print(f"{key}: {len(r)} tweets, {utc(r[0][1]):%d %B %H:%M:%S} to {utc(r[-1][1]):%d %B %H:%M:%S} UTC; posted out of number order: {(g < 0).sum()}; missing {total - len(r)}: {sorted(set(range(total)) - set(n))[:40]}")
    print(f"   seconds between neighbours: 10% {np.percentile(g[k == 1], 10):.1f}, median {u:.1f}, 90% {np.percentile(g[k == 1], 90):.1f}")
    loc = np.array([np.median(g[max(0, i - 15):i + 16][k[max(0, i - 15):i + 16] == 1]) for i in range(len(g))])
    for s in sorted(set(k)):
        q = g[k == s] / loc[k == s]; print(f"   {s - 1} numbers skipped: {len(q)} times, pause {np.median(q):.2f} times the usual one nearby (10-90%: {np.percentile(q, 10):.2f} to {np.percentile(q, 90):.2f})")
    print("   pauses over 5 minutes (after number, minutes):", [(int(n[i]), round(g[i] / 60, 1)) for i in np.flatnonzero(g > 300)])

print("\n3. Letters: each clip's transcript, seconds of sound, lowest match")
for key in ("el", "ria", "lee", "april-10", "nil", "point"):
    r = list(csv.DictReader(open(f"transcripts/twitter/{key}.csv", encoding="utf-8"))); s = [float(d["seconds"]) for d in r]; m = [float(d["score"]) for d in r]
    ru = [float(d["runner_up"].split()[-1]) for d in r]; c = {}
    for d in r: c[d["transcript"]] = c.get(d["transcript"], 0) + 1
    e = len(r) / 36; chi = sum((c.get(x, 0) - e) ** 2 / e for x in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"); lo, hi = min(c, key=c.get), max(c, key=c.get)
    print(f"{key}: {len(r)} clips; sound {min(s)} to {max(s)} s; match at least {min(m)}, second best at most {max(ru)}; {len(c)} characters, from {lo} {c[lo]} to {hi} {c[hi]}, unevenness {chi:.1f} (35 expected)")

print("\n4. Saved pages of SECOND and STRAND: number, time, length")
R = []
for f in glob.glob("sources/web-finds/twitter-wayback/*unfavorablesemi_status*.json"):
    j = json.load(open(f)); m = re.match(r"♐(SECOND|STRAND) (\d+)", j["text"])
    if m: R.append((int(j["id_str"]), m[1], int(m[2]), j["extended_entities"]["media"][0]["video_info"]["duration_millis"], j["extended_entities"]["media"][0]["id"]))
R.sort(); print(len(R), "pages; lengths in ms", sorted({(r[1], r[3]) for r in R}), "; seconds from upload to post", round(min(((r[0] >> 22) - (r[4] >> 22)) / 1000 for r in R), 1), "to", round(max(((r[0] >> 22) - (r[4] >> 22)) / 1000 for r in R), 1))
for p, q in zip(R, R[1:]):
    if p[1] == q[1] and q[2] > p[2]: print(f"   {p[1]} {p[2]} to {q[2]}: {((q[0] >> 22) - (p[0] >> 22)) / 1000 / (q[2] - p[2]):.2f} s a number")
for name, i in (("SECOND 926", 939728823721000960), ("SECOND II 0", 939729238529323009), ("SECOND 503", 939659564466786304), ("SECOND 506", 939660051660328960), ("SECOND 1807", 940026397648711680), ("SECOND 1980", 940075767521669120), ("EL 0", 707060725135646721), ("EL 311", 707115890362490880), ("574016", 743534572923719680), ("NIL 30662", 743498928180563968), ("DEPTH 30000", 801263953015881728), ("POINT 5818", 831074953835454464), ("REVI", 946188691042684929), ("tweet of 25 November", 934524815863701504), ("tweet of 31 December", 947613244260343808), ("garbled tweet", 711024340754669568)):
    print(f"   {name}: {utc(i):%Y-%m-%d %H:%M:%S} UTC")
ids = [int(x) for x in re.findall(r"status/(\d+)", open("sources/community-wiki/docs/FMI.md", encoding="utf-8").read())]
print("   FMI's 17 links, seconds after the first:", [round(((i >> 22) - (ids[0] >> 22)) / 1000) for i in ids], "first", utc(ids[0]))

print("\n5. The short videos: frames, repeats and row length. Colour = middle value of each frame's 2,500 pixels")
def video(p):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "yuv444p", "-f", "rawvideo", "-"], capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, 3, 2500); return np.median(f, 2), f
def sound(p): return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=sample_rate,channels", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip() or "no sound track"
def rate(c):
    """25 pictures a second saved at 30: one frame in six is a repeat. Which place in six never brings a new colour?"""
    d = np.abs(np.diff(c, axis=0)).max(1) > 4; ch = [int(d[(p - 1) % 6::6].sum()) for p in range(6)]; return d, ch
def short(name, parts):
    cs, keep = [], []
    for p in parts:
        c, f = video(p); d, ch = rate(c); cs.append(c); q = int(np.argmin(ch)); same = ch[q] == 0
        keep.append(c[[i for i in range(len(c)) if not (same and i and i % 6 == q)]] if same else c)
        print(f"  {name} {p.split('/')[-1]}: {len(c)} frames, {sound(p)}; colour changes at {int(d.sum())} of {len(c) - 1}; by place in six {ch}; without repeats {len(keep[-1])}")
    return np.concatenate(cs), np.concatenate(keep)
for name, parts, hi in (("REVI", [SAVED + "♐REVI.mp4"], 200), ("FMI", [SAVED + f"FMI series/♐FMI {i}.mp4" for i in range(16)], 300), ("DDR DONE", [SAVED + "♐DDR_DONE.mp4"], 100), ("574016", [SAVED + "♐574016.mp4"], 150)):
    a, b = short(name, parts); report(f"{name}, every frame ({len(a)})", a.astype(float), hi)
    if len(b) != len(a): report(f"{name}, without repeats ({len(b)})", b.astype(float), hi)
# STRAND, SECOND and the pictures' sizes are in later.py
