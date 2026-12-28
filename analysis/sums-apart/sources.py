"""The known sounds from which sums are planted, each brought to a wave of two heights (+1, -1) with its own slow or fast edges.
PY -B sources.py WORK     (WORK: an empty folder; writes WORK/src/NAME.npy, at 44,100 values a second)"""
import subprocess, sys, numpy as np
from pathlib import Path
from scipy.signal import butter, sosfiltfilt, medfilt
P = Path(__file__).resolve().parents[2]; SC = P / "one-offs/second-channel"; YR = P / "sources/web-finds/youtube-reuploads"; S = 44100
def dec(f, a, n):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(a), "-t", str(n), "-i", str(f), "-map", "0:a:0", "-ar", str(S), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout
    c = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", str(f)], stdin=subprocess.DEVNULL, capture_output=True, text=True).stdout.strip().strip(","))
    return np.frombuffer(r, "<f4").reshape(-1, c).astype("f8")
def over(x, rest=.9):               # made too loud, so that 90% of the values stand at the limit
    x = sosfiltfilt(butter(2, 10, "high", fs=S, output="sos"), x); a = np.abs(x); t = np.quantile(a[a > .02 * a.max()], 1 - rest); return np.clip(x / t, -1, 1)
one = lambda pat, d=SC: sorted(d.glob(pat))[0]
KNOWN = {  # name: file, start, length (seconds), channel
 "loyal": (P / "one-offs/ot-channel/LOYAL.webm", 60, 140, 0), "retio": (one("RETIO*"), 20, 140, 0), "diagonal": (one("*DIAGONAL*"), 60, 140, 0), "crimp": (one("*CRIMP*"), 1, 88, 0),
 "brill49999": (one("♐BRILL 49999*"), 60, 140, 0), "bring": (one("*BRING*.webm"), 60, 140, 0), "relock": (one("RELOCK*"), 60, 140, 0), "redloc": (one("REDLOC*"), 60, 140, 0),
 "lock": (one("*LOCK-P5*", P / "one-offs/first-channel"), 60, 140, 0), "delock": (one("*DELOCK*", P / "one-offs/first-channel"), 10, 140, 0), "holdout": (one("HOLDOUT*"), 60, 140, 0),
 "nbrill": (one("*N_ BRILL*"), 60, 140, 0), "cullet": (one("*CULLET*", P / "one-offs/ot-channel"), 60, 140, 0), "crem": (one("CREM*"), 2, 88, 0), "hull": (one("*HULL*"), 1, 18, 0),
 "y9tj": (one("9tj*.mp4", YR), 1, 70, 0), "yr9F": (one("r9F*.mp4", YR), 1, 70, 0), "yti": (one("ti-d*.mp4", YR), 1, 70, 0), "yvO": (one("vOra*.mp4", YR), 1, 70, 0), "yFC3": (one("FC3*.mp4", YR), 1, 70, 0), "yZi": (one("Zi-u*.mp4", YR), 1, 58, 0)}
def hold(v):                        # 0 = not known: the last known side goes on
    i = np.where(v != 0, np.arange(len(v)), 0); np.maximum.accumulate(i, out=i); return v[i]
if __name__ == "__main__":
    W = Path(sys.argv[1]) / "src"; W.mkdir(exist_ok=True)
    def put(n, x): x = x.astype("f4"); np.save(W / (n + ".npy"), x); s = hold(np.where(np.abs(x) > .5, np.sign(x), 0)); print("%-11s %5.0f s  changes a second %5.0f  at the limit %.2f  up %.2f" % (n, len(x) / S, (np.diff(s) != 0).sum() / len(x) * S, (np.abs(x) > .97).mean(), (s > 0).mean()), flush=True)
    for n, (f, a, l, c) in KNOWN.items(): put(n, over(dec(f, a, l)[:, c]))
    # JALVINSACH: sound A is played three times, B once; where one playing stands at full height, both are known (analysis/jalvinsach-layers)
    f = one("JALV*"); a, l = 600, 140; x = [dec(f, a + d, l)[:, 0] for d in (0, 3609.5226, 7264.2674)]; m = min(map(len, x)); x = [q[:m] for q in x]; s = np.zeros(m); print("JALVINSACH, playings that contradict one another: %s" % [round(float((q[(np.abs(q) > .8) & (np.abs(x[0]) > .8)] * x[0][(np.abs(q) > .8) & (np.abs(x[0]) > .8)] < 0).mean()), 5) for q in x[1:]])
    for q in x: s = np.where((s == 0) & (np.abs(q) > .6), np.sign(q), s)
    print("  A read directly at %.3f of the samples" % (s != 0).mean()); A = hold(s); x0 = np.where(np.abs(x[0]) > .6, np.sign(x[0]), 0); B = np.where(x0 != 0, x0, -A); soft = lambda z: np.clip(1.6 * np.convolve(medfilt(z, 15), np.ones(15) / 15, "same"), -1, 1); put("jalvA", soft(A)); put("jalvB", soft(B))
    # LOVE: heights -0.59, -0.41, -0.11, 0.07 = louder sound (step 0.48) + quieter sound (step 0.18)
    x = dec(one("LOVE*"), 0, 108)[:, 0]; H = np.array([-.59, -.41, -.11, .07]); d = np.abs(x[:, None] - H); k = d.argmin(1); ok = d.min(1) < .06; print("LOVE: within 0.06 of a height: %.2f" % ok.mean()); soft = lambda z: np.clip(1.6 * np.convolve(z, np.ones(3) / 3, "same"), -1, 1)
    put("loveloud", soft(hold(np.where(ok, np.where(k > 1, 1, -1), 0)))); put("lovequiet", soft(medfilt(hold(np.where(ok, np.where(k % 2 == 1, 1, -1), 0)).astype(float), 31)))
