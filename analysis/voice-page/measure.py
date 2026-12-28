"""Numbers for the wiki page "The unknown voice". Run from the project folder:
  OMP_NUM_THREADS=1 nice python3 -B analysis/voice-page/measure.py > analysis/voice-page/measure.txt
1. Lays the commonest clip of every character, from the original series and from BRILL, over the full recording (video 100453), and
   asks where each cut starts and ends. If the characters were recorded or stored one by one and joined afterwards, two cuts could
   not share a moment of sound. If they were cut from one running recording, they can.
2. The recording's spectrum: where it is silent, and how sharply.
"""
import subprocess, json, csv, glob, os, collections as C, numpy as np
from scipy.signal import welch
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; R = 16000
def dec(f, r=R): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", str(r), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
FULL = glob.glob("viewer/review/source/*100453-*")[0]; segs = {s["letter"]: s for s in json.load(open("viewer/review/segments.json"))}
db = lambda v: 10 * np.log10(v + 1e-20)
def clips():
    by = C.defaultdict(C.Counter); ex = {}
    for v in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")):
        k = v["char"], v["series"], v["audio_md5"]; by[k[:2]][k[2]] += 1; ex.setdefault(k, os.path.basename(v["path"]))
    return {(c, s): (n.most_common(1)[0][1], "archive-org/first-channel-clips/" + ("original/" if s == "unnamed" else "brill/") + ex[c, s, n.most_common(1)[0][0]]) for (c, s), n in by.items() if c in list(A) + ["ABC"]}
def place(a, x):
    "start and end of the cut in the recording (s), likeness over the whole cut, lag in samples"
    e = np.array([np.sqrt((a[i:i + 160] ** 2).mean()) for i in range(0, len(a) - 160, 160)]); nz = np.flatnonzero(e > 5e-5); i0, i1 = nz[0] * 160, (nz[-1] + 1) * 160
    u = a[i0:i1]; n = len(u); m = 1 << (len(x) + n).bit_length()
    c = np.fft.irfft(np.fft.rfft(x, m) * np.conj(np.fft.rfft(u, m)), m)[:len(x) - n]; cs = np.r_[0, np.cumsum(x * x)]
    q = c / np.sqrt((cs[n:n + len(c)] - cs[:len(c)]) * (u @ u) + 1e-12); j = int(q.argmax()); best = q[j]; q[max(0, j - 3200):j + 3200] = 0
    return j / R, (j + n) / R, best, q.max(), j - i0
if __name__ == "__main__":
    x = dec(FULL); K = clips(); P = {}; print("1. Where each cut lies in the recording (s). Likeness: 1 is identical")
    for (c, s) in sorted(K, key=lambda k: (k[1], (A + "*").find(k[0]) if len(k[0]) == 1 else 99)):
        n, f = K[c, s]; a = dec(f); P[c, s] = *place(a, x), a; p = P[c, s]
        ok = "" if len(c) > 1 or p[0] <= segs[c]["start"] <= p[1] else "  WRONG PLACE"
        print(f"   {s:8}{c:4}{n:6} videos  file {len(a)/R:.2f} s  cut {p[0]:6.2f} to {p[1]:6.2f}  likeness {p[2]:.4f}, next place {p[3]:.2f}{ok}")
    for s in ("unnamed", "brill"):
        print(f"   overlaps between neighbouring cuts, {s}: length, likeness of the shared stretch to the recording in each cut, and in brackets the likeness beaten by 1 in 100 wrong places in the quiet parts"); k = m = 0
        for c, d in zip(A, A[1:]):
            p, q = P[c, s], P[d, s]; o = p[1] - q[0]
            if o < .06: continue
            m += 1; i, j = int((q[0] + .01) * R), int((p[1] - .01) * R); w = x[i:j]; L = []; N = []
            quiet = [t for t in range(0, int(62.5 * R) - len(w), 37) if abs(t - i) > R // 2 and x[t:t + len(w)].std() < 2 * w.std()]
            for z in (p, q): u = z[5][i - z[4]:j - z[4]]; L.append(np.corrcoef(u, w)[0, 1]); N.append(np.percentile([np.corrcoef(u, x[t:t + len(w)])[0, 1] for t in quiet], 99))
            k += L[0] > N[0] and L[1] > N[1]; print(f"      {c}{d} {o:.2f} s  {L[0]:.2f} ({N[0]:.2f})  {L[1]:.2f} ({N[1]:.2f})")
        print("     ", k, "of", m, "pass in both cuts")
    st = np.array([segs[c]["start"] for c in A]); print("   pace: one every", (st[-1] - st[0]) / 35, "s; gaps", np.diff(st).min(), "to", np.diff(st).max())
    y = dec(FULL, 44100); print("2. Spectrum. length", len(y) / 44100)
    f, a = welch(np.concatenate([y[int(s["start"] * 44100):int((s["start"] + s["length"]) * 44100)] for s in segs.values()]), 44100, nperseg=4096); d = db(a)
    for q in (300, 1000, 1500, 1640, 1690, 1730, 1800, 3000, 4500, 4740, 4780, 4802, 4823, 4845, 4900, 8000, 12700, 12950, 13200, 15000): print(f"   {q:6} Hz {d[abs(f - q).argmin()]:.0f} dB")
    B = lambda z, lo, hi: db((lambda f, a: a[(f >= lo) & (f < hi)].sum())(*welch(z, 44100, nperseg=1024)))
    print("   high part (4,900 to 12,900 Hz) against low part (90 to 1,700 Hz), whole cut and its loudest 50 ms, dB")
    for c in A:
        i = int((segs[c]["start"] - .15) * 44100); z = y[i:i + int((segs[c]["length"] + .6) * 44100)]; W = 2205
        hi = max(B(z[k:k + W], 4900, 12900) for k in range(0, len(z) - W, W)); lo = max(B(z[k:k + W], 90, 1700) for k in range(0, len(z) - W, W)); mid = max(B(z[k:k + W], 1800, 4700) for k in range(0, len(z) - W, W))
        print(f"      {c} low {lo:.0f} middle {mid:.0f} high {hi:.0f}")
