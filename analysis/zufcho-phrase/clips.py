"""Search of CHECKS.txt, part 2, for the short clips outside the list.   python -B clips.py FOLDER SECONDS   Twitter series first, then the first channel in random order (seed 7), until SECONDS have passed.
The clips are joined with 0.4 s of silence between them to blocks of 380 s, left and right; the difference is not searched here. Writes FOLDER/clips.tsv (finds; kept here as clips-places.tsv) and FOLDER/clips-done.tsv (series, clips, seconds)."""
import sys, collections; from lib import *
W = Path(sys.argv[1]); END = time.time() + float(sys.argv[2]); A = P / "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive"; have = {l.rstrip("\n").split("\t")[4] for l in open(P / "analysis/side-difference/list.tsv")}
E = (".mp4", ".webm", ".mkv", ".m4a"); find = lambda d: sorted(str(f.relative_to(P)) for f in d.rglob("*") if f.suffix in E); rng = np.random.default_rng(7)
tw = [f for f in find(A / "Twitter") + find(A / "First Youtube") if f not in have]; fi = [f for f in find(P / "archive-org/first-channel-clips") if f not in have]; tw = [tw[i] for i in rng.permutation(len(tw))]; fi = [fi[i] for i in rng.permutation(len(fi))]
print(len(tw), "clips of Twitter and OR,", len(fi), "of the first channel", flush=True); M = Detector(sources()[0]); M.least = FLOOR; out = open(W / "clips.tsv", "w"); done = collections.Counter(); secs = collections.Counter(); n = 0; bad = 0; seen = set(); twin = 0
def flush(side, parts, marks):
    if not parts: return
    x = np.concatenate(parts); rows, c = M.look(x)
    for r in rows:
        if r[1] >= .2 or r[7] >= .08: i = np.searchsorted([m[0] for m in marks], r[2] + .05, "right") - 1; print(side, r[0], "%.4f" % r[1], "%.2f" % (r[2] - marks[i][0]), r[3], "%.4f" % r[4], "%.4f" % r[5], r[6], "%.4f" % r[7], "%.4f" % r[8], marks[i][1], sep="\t", file=out, flush=True)
buf = {0: [[], [], 0], 1: [[], [], 0]}; gap = np.zeros(int(.4 * SR), "f4")
TW = set(tw)
for f in tw + fi:
    if time.time() > END: break
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-t", "60", "-i", str(P / f), "-map", "0:a:0", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout; a = np.frombuffer(b, "<f4").reshape(-1, 2).T; key = f.split("/")[-2] if f in TW else f.split("/")[2]; done[key] += 1
    if a.shape[1] < 1000: bad += 1; continue
    h = hash(b)
    if h in seen: twin += 1; continue
    seen.add(h); secs[key] += a.shape[1] / SR
    for s in ((0,) if np.abs(a[0] - a[1]).max() < 1e-4 else (0, 1)):
        B = buf[s]
        if a[s].std() < 3e-5: continue
        if B[2] + len(a[s]) + len(gap) > BLOCK * SR: flush(s, B[0], B[1]); buf[s] = B = [[], [], 0]
        B[1].append((B[2] / SR, f)); B[0] += [a[s].copy(), gap]; B[2] += len(a[s]) + len(gap)
    n += 1
    if n % 2000 == 0: print(n, dict(done), "%.0f s left" % (END - time.time()), flush=True)
for s, B in buf.items(): flush(s, B[0], B[1])
with open(W / "clips-done.tsv", "w") as g: [print(k, done[k], "%.0f" % secs[k], sep="\t", file=g) for k in done]; print("no sound", bad, "identical to an earlier clip", twin, sep="\t", file=g)
