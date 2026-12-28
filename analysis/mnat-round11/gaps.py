"""Which soundtracks have the voice's gap (1,700 to 4,800 Hz)? Marks: CHECKS.txt, test 3.
   nice PY -B analysis/mnat-round11/gaps.py > analysis/mnat-round11/gaps.txt"""
import glob, os, subprocess, sys, numpy as np
R = 16000; N = 2048; WIN = np.hanning(N); f = np.fft.rfftfreq(N, 1 / R); B = [(f >= a) & (f <= b) for a, b in ((1000, 1500), (5200, 6500), (2200, 4400), (1450, 1650), (1750, 1950), (4200, 4600), (4900, 5300))]
def windows(x):
    """per half second of x (1 s long): the seven levels in dB"""
    n = len(x) // (R // 2) - 1
    if n < 1: return np.zeros((0, 7))
    seg = np.lib.stride_tricks.sliding_window_view(x, N)[::N // 2]; P = np.empty((len(seg), 7))
    for i in range(0, len(seg), 4096): q = np.abs(np.fft.rfft(seg[i:i + 4096] * WIN, axis=1)) ** 2 / (R * (WIN ** 2).sum()) * 2; P[i:i + 4096] = np.stack([q[:, b].mean(1) for b in B], 1)
    c = np.concatenate([np.zeros((1, 7)), np.cumsum(P, 0)]); a = np.arange(n) * (R // 2) // (N // 2); e = np.minimum(a + R // (N // 2) - 1, len(P)); return 10 * np.log10((c[e] - c[a]) / np.maximum(e - a, 1)[:, None] + 1e-20)
def count(L): return (L[:, 0] - L[:, 2] >= 12) & (L[:, 1] - L[:, 2] >= 12) & (L[:, 3] - L[:, 4] >= 12) & (L[:, 6] - L[:, 5] >= 12) & (L[:, 0] > -110) & (L[:, 1] > -110)
def sides(path):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-map", "0:a:0", "-af", "aformat=channel_layouts=stereo", "-ar", str(R), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL); keep = np.zeros((0, 2), "f4"); out = [[], [], []]
    while True:
        b = p.stdout.read(8 * R * 300)
        if not b: break
        x = np.concatenate([keep, np.frombuffer(b[:len(b) // 8 * 8], "<f4").reshape(-1, 2)]); m = (len(x) // (R // 2) - 1) * (R // 2)
        if m <= 0: keep = x; continue
        for k, y in enumerate((x[:, 0], x[:, 1], x[:, 0] - x[:, 1])): out[k].append(count(windows(y[:m + R // 2])))
        keep = x[m:]
    return [np.concatenate(o) if o else np.zeros(0, bool) for o in out]
def runs(c):
    r = []; s = None
    for i, v in enumerate(list(c) + [False]):
        if v and s is None: s = i
        if not v and s is not None:
            if i - s >= 2: r.append((s / 2, (i - 1) / 2 + 1))
            s = None
    return r
if __name__ == "__main__":
    from knocks import K, S, CH, D
    rng = np.random.default_rng(3); V = [g for s, v in S.items() if s != "12" for g, t in v.values() if len(t) == 1 and t in CH]; hit = lambda F: sum(sides(D + g)[0].any() for g in F)
    print("CONTROLS: voice clips", hit([V[i] for i in rng.choice(len(V), 100, replace=False)]), "of 100; seasons 12 and 15:", hit([g for g, _ in K] + [g for g, _ in S["15"].values()]), "of", len(K) + len(S["15"]), flush=True); tot = 0; Y = "archive-org/unfavorablesemicircle_201912/youtube2/"; files = [l.split("\t")[0] for l in open("analysis/inputs/voice-in-long-videos.tsv", encoding="utf-8")][1:]; files = [q for q in files if q.endswith((".webm", ".mp4", ".mkv"))] + sorted(glob.glob(Y + "♐SLIM*") + glob.glob(Y + "♐MOTH 0-*") + glob.glob("archive-org/unfavorable-semicircle-archive/extracted/*/Third YouTube/♐*")); missing = [q for q in files if not os.path.exists(q)]; print("files", len(files), "not found", missing, flush=True)
    for p in files:
        if p in missing: continue
        s = sides(p); tot += len(s[0]) / 2
        for n, c in zip(("left", "right", "left minus right"), s):
            r = runs(c)
            if r: print(os.path.basename(p), "|", n, "|", len(r), "passages,", sum(b - a for a, b in r), "s:", " ".join(f"{a:.1f}-{b:.1f}" for a, b in r[:12]), flush=True)
    print("soundtracks", len(files), "hours", round(tot / 3600, 1))
