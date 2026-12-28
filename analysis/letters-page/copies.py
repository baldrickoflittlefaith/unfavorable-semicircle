"""Are any two videos of the first channel exact copies, picture and sound? Looks at every video that shares season, sound, colour and (if it
shows) dot place with another, decodes all of its frames, and compares them and the sound track, bit for bit.
Run from the project folder: python3 -B analysis/letters-page/copies.py WORK > analysis/letters-page/copies.txt
WORK comes from "bash analysis/work-folder.sh WORK videos". About 25,000 videos, 10 to 20 minutes. Keeps the checksums in WORK/copies.pkl."""
import csv, sys, os, subprocess, pickle, collections as C, numpy as np
from concurrent.futures import ThreadPoolExecutor
W = sys.argv[1]; z = dict(np.load("analysis/layout/tab.npz", allow_pickle=True))
R = list(csv.DictReader(open(W + "/hunt/videos.csv", encoding="utf-8"))); assert len(R) == len(z["num"]) == 77417
rgb = np.rint(z["rgb"]).astype(int); vis = z["depth"] > 12
g = C.defaultdict(list)
for i, r in enumerate(R): g[r["series"], r["season"], r["char"], tuple(rgb[i]), (int(z["dx"][i]), int(z["dy"][i])) if vis[i] else None].append(i)
idx = [i for v in g.values() if len(v) > 1 for i in v]
def sums(i):
    return subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", R[i]["path"], "-map", "0:v:0", "-map", "0:a:0?", "-c:v", "rawvideo", "-c:a", "copy", "-f", "streamhash", "-hash", "md5", "-"], capture_output=True, text=True).stdout.split()
keep = W + "/copies.pkl"
if os.path.exists(keep): H = pickle.load(open(keep, "rb"))
else:
    with ThreadPoolExecutor(6) as ex: H = dict(zip(idx, ex.map(sums, idx)))
    pickle.dump(H, open(keep, "wb"))
good = {i: (x[-4], x[-1]) for i, x in H.items() if len(x) > 6 and x[-3] == "1," and x[-6] == "0,"}
print("videos that could have a copy:", len(idx), "| read:", len(good), "| no sound track or unreadable:", len(idx) - len(good))
same = C.defaultdict(list); pic = C.defaultdict(list)
for i, x in good.items(): same[x].append(i); pic[x[0], R[i]["char"]].append(i)
name = lambda i: ("BRILL" if R[i]["series"] == "brill" else "season " + R[i]["season"])
n = C.Counter(); ex = C.defaultdict(list)
for v in same.values():
    if len(v) > 1: n[name(v[0])] += len(v) * (len(v) - 1) // 2; ex[name(v[0])].append([R[i]["title"] + " " + R[i]["char"][:20] for i in v])
print("PAIRS THAT ARE EXACT COPIES, picture and sound:", dict(n) or "none"); [print("  ", k, len(v), "groups, such as", v[:8]) for k, v in ex.items()]
m = C.Counter(); [m.update({name(v[0]): len(v) * (len(v) - 1) // 2}) for v in pic.values() if len(v) > 1]
print("pairs with an identical picture and the same label, whatever the sound file:", dict(m))
for s in ("season 6", "season 7", "season 16", "season 17"):   # how dark are the pictures of the copies? A black dot on a dark colour is lost in compression
    c = [rgb[v[0]].max() for v in same.values() if len(v) > 1 and name(v[0]) == s]; print(f"   {s}: brightest of these pictures has {max(c)} of 255 in its strongest colour, and no dot shows in any" if not any(vis[i] for v in same.values() if len(v) > 1 and name(v[0]) == s for i in v) else f"   {s}: some show a dot")
b = [i for i, r in enumerate(R) if r["season"] == "12" and not rgb[i].any()]; m = [i for i, r in enumerate(R) if r["season"] == "12"]
all12 = C.Counter(R[i]["audio_md5"] for i in m); c = C.Counter(R[i]["audio_md5"] for i in b); k = len(all12); v = np.array(list(c.values()))
sim = np.random.default_rng(1).multinomial(len(b), [1 / k] * k, 50000); d = (sim > 0).sum(1); p = (sim * (sim - 1) // 2).sum(1); t = (sim > 2).sum(1)
print(f"season 12: {len(b)} black videos, {len(c)} of its {k} sounds. Copies: {np.sum(v*(v-1)//2)} pairs, {np.sum(v>2)} sound(s) more than twice. Random picks with nothing removed: {d.mean():.0f} sounds, {p.mean():.0f} pairs, {t.mean():.0f} more than twice. As few pairs as seen: {np.mean(p <= np.sum(v*(v-1)//2)):.5f} of the time; as many sounds: {np.mean(d >= len(c)):.5f}")
