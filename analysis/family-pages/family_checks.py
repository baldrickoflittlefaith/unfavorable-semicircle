"""Small measurements for the pages of the LOCK and BRILL families and their neighbours. Frame lists come from viewer/composites, the rest from the videos.
  nice python3 -B analysis/family-pages/family_checks.py > analysis/family-pages/family_checks.txt      (from the project's top folder)"""
import subprocess, glob, numpy as np
from PIL import Image
cor = lambda a, b: float(np.corrcoef(np.ravel(a), np.ravel(b))[0, 1])
rgb = lambda n: np.fromfile(f"viewer/composites/{n}.rgb", np.uint8).reshape(-1, 3).astype(float)
def one(p): return glob.glob(p)[0]
def frames(p, w=50, h=50, pix="gray"):
    r = subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-i", p, "-pix_fmt", pix, "-fps_mode", "passthrough", "-f", "rawvideo", "-"], capture_output=True).stdout; c = 3 if pix == "rgb24" else 1; return np.frombuffer(r, np.uint8).reshape((-1, h, w) + ((3,) if c == 3 else ()))
def sound(p, rate=44100, extra=()):
    ch = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().strip(","))
    r = subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-i", p, "-map", "0:a:0", *extra, "-ar", str(rate), "-f", "f32le", "-"], capture_output=True).stdout; return np.frombuffer(r, "<f4").reshape(-1, ch).astype(float)
def probe(p): return subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,sample_rate,channels:format=duration", "-of", "compact=p=0:nk=1", p], capture_output=True, text=True).stdout.split()
S = "one-offs/second-channel/"; F = "one-offs/first-channel/"
for n, p in (("LOCK", F + "*LOCK-P5*"), ("RELOCK", S + "RELOCK*"), ("DELOCK", F + "*DELOCK*"), ("REDLOC", S + "REDLOC*"), ("CRIMP", S + "*CRIMP*"), ("BRILL B", F + "*BRILL B*"), ("BRILL 49999 long", S + "*49999-D9*"), ("N* BRILL", S + "*N_ BRILL*")): print("file", n, probe(one(p)))

print("\nN* BRILL"); N = rgb("one-offs/n-brill"); T = {}
z = np.load("analysis/layout/tab.npz", allow_pickle=True); w_ = z["season"] == 99; T = {int(a): list(c) for a, c in zip(z["num"][w_], z["rgb"][w_].astype(float)) if a < 5000}
P = np.asarray(Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB")).astype(float); P = P.reshape(-1, 3) if P.shape[1] == 1000 else None
fps = len(N) / 25007; print("frames", len(N), "=", round(len(N) / 5000, 3), "for each of 5,000; changes of colour:", int((abs(np.diff(N, axis=0)).max(1) > 3).sum()))
# one colour for each five-second place: the middle frame
k = np.arange(5001); per = len(N) / 5001.4; mid = np.clip(((k + .5) * 5 * len(N) / 25007).astype(int), 0, len(N) - 1); M = N[mid].mean(1); ks = [i for i in range(5000) if i in T]; t = np.array([np.mean(T[i]) for i in ks])
print("colour in the middle of each five seconds against the BRILL video of the same number:", len(ks), "videos, likeness", round(cor(M[ks], t), 4), "; moved by one:", round(cor(M[np.array(ks[:-1]) + 1], t[:-1]), 3)); miss = [i for i in range(5000) if i not in T]; print("numbers under 5000 with no BRILL video:", len(miss), miss)
if P is not None: print("the missing ones against the 2022 picture: N* BRILL", M[miss].round().astype(int).tolist(), "picture", P[miss].mean(1).round().astype(int).tolist())

print("\nBRILL B"); q = frames(one(F + "*BRILL B*"), pix="rgb24"); z = np.median(q.reshape(-1, 3), 0); d = abs(q.astype(int) - z).max(3); print("frames", len(q), "middle colour", z, "; pixels over 12 levels away in the first frame:", int((d[0] > 12).sum()), [(int(x), int(y), q[0, y, x].tolist()) for y, x in zip(*np.nonzero(d[0] > 12))][:14], "; largest change between first and last frame", int(abs(q[0].astype(int) - q[-1]).max())); a = sound(one(F + "*BRILL B*")); print("sound: channels", a.shape[1], "samples", len(a), "largest value", float(abs(a).max()))

print("\nREDLOC"); q = frames(one(S + "REDLOC*"), 100, 100); m = q.max(0).astype(float); print("frames", len(q), q.shape[1:], "; pixels ever over 40:", int((m > 40).sum()), "of", m.size)
def edge(m):
    o = []
    for A in (m, m.T): s = [cor(np.roll(A[-1], j), A[0]) for j in range(len(A[0]))]; inside = [cor(A[i], A[i + 1]) for i in range(len(A) - 1)]; o.append((round(s[0], 3), int(np.argmax(s)), round(max(s), 3), round(float(np.median(s)), 3), round(float(np.median(inside)), 3)))
    return o
print("opposite edges, (likeness as they stand, best shift, its likeness, middle of all shifts, neighbours inside), top-bottom then left-right:", edge(m))

print("\nCRIMP"); p = one(S + "*CRIMP*"); q = frames(p); m = q.max(0); mv = abs(np.diff(q.astype(int), axis=0)).mean((1, 2)); print("frames", len(q), q.shape[1:], "; frames that differ from the one before:", int((mv > 1).sum())); a = sound(p); n = len(q); fr = len(a) / n; lo = np.array([np.sqrt((a[int(i * fr):int((i + 1) * fr)] ** 2).mean(0)) for i in range(n)]); w = 15
act = np.array([mv[max(0, i - w):i + w].mean() for i in range(n - 1)]); on = lo[:-1] > .02; still = act < .05; print("sound seconds", round(len(a) / 44100, 2), "; share of time with sound, left and right:", on.mean(0).round(3), "; still picture (one second round each frame):", round(float(still.mean()), 3), "; sound present while still:", on[still].mean(0).round(3), "; while moving:", on[~still].mean(0).round(3))
r = a[:, 1]; u = r[int(20 * 44100):int(21 * 44100)] if abs(r[int(20 * 44100):int(21 * 44100)]).max() > .02 else r[:44100]; c = [(cor(u[:-d], u[d:]), d) for d in range(1000, 4000)]; print("right side repeats every", max(c)[1], "samples =", round(max(c)[1] / 44.1, 2), "ms, likeness", round(max(c)[0], 4))

print("\nRELOCK"); a = sound(one(S + "RELOCK*"), 4000); lv = np.sqrt((a[:len(a) // 200 * 200].reshape(-1, 200, 2) ** 2).mean(1)).max(1); q = lv < .004; st = np.flatnonzero(np.diff(np.r_[0, q.astype(int)]) == 1) * .05; en = np.flatnonzero(np.diff(np.r_[q.astype(int), 0]) == -1) * .05; print("length", round(len(a) / 4000, 2), "s; quiet stretches (both sides under 0.004):", len(st)); g = np.diff(st); print("start to start, middle and middle half:", np.percentile(g, [50, 25, 75]).round(2) if len(g) else None, "; lengths, middle:", round(float(np.median(en[:len(st)] - st[:len(en)])), 2) if len(st) else None, "; first ten starts:", st[:10].round(2).tolist()); print("level by minute (rms):", [round(float(np.sqrt((lv[i:i + 1200] ** 2).mean())), 3) for i in range(0, len(lv), 1200)]); L, K = rgb("one-offs/lock"), rgb("one-offs/relock"); d = abs(L.mean(1) - K.mean(1)); print("frames", len(L), len(K), "likeness", round(cor(L, K), 5), "; brightness differs by over 3 levels in", int((d > 3).sum()), "frames, most", round(float(d.max()), 1))
