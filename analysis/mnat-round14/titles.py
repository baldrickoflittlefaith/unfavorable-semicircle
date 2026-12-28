"""Test 10: are STOVE, ROAR, REDUCE, SLIM 4, SINK and RECAP named as titles anywhere in what is held? Capital letters only. Run: python3 -B titles.py"""
import os, re, html
W = ["STOVE", "ROAR", "REDUCE", "SLIM 4", "SINK", "RECAP", "SLIM 3", "MOTH 45", "MOTH 46", "HARVEST"]; H = {w: [] for w in W}; n = 0
R = {w: re.compile(r"(?<![A-Za-z0-9])" + w.replace(" ", r"[ _]") + r"(?![A-Za-z0-9])") for w in W}
for top in ("sources/web-finds", "sources/community-wiki", "analysis/videos.csv", "analysis/coverage/videos.tsv", "analysis/better-copies/packed.tsv"):
    for d, _, fs in (os.walk(top) if os.path.isdir(top) else [(os.path.dirname(top), 0, [os.path.basename(top)])]):
        for f in fs:
            p = os.path.join(d, f)
            for w in W:
                if R[w].search(f): H[w].append((p, "file name"))
            if os.path.getsize(p) > 60e6 or f.rsplit(".")[-1].lower() in ("png", "jpg", "jpeg", "webp", "mp4", "webm", "mp3", "gif", "flac", "ogg", "wav", "pdf", "svg"): continue
            t = html.unescape(open(p, errors="ignore").read()); n += 1
            for w in W:
                for m in R[w].finditer(t): H[w].append((p, t[max(0, m.start() - 90):m.end() + 90].replace("\n", " ")))
print("files read:", n, "(the last four words are the control: they must be found)")
for w in W:
    print(f"\n{w}: {len(H[w])} places in {len({a for a, _ in H[w]})} files")
    if w in W[:6]:
        for a, b in H[w][:12]: print("   ", a, "|", b)
