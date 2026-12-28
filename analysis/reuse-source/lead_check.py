"""The lead's own check: is RUN's handshake ZUFCHO's YouTube copy? In the second half of the handshake, write each copy as a x ZUFCHO + b x HARVEST, band by band (150 to 2,500 Hz),
in short overlapping frames. A copy made from ZUFCHO's file needs a=1, b=0. A copy made from the maker's file shares neither one's errors and needs both. DUAL, on an accepted channel, is the comparison. python3 -B lead_check.py"""
import subprocess, numpy as np
R = 44100; A = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/"
rd = lambda p, ch=0, t=8: np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-t", str(t), "-map", "0:a:0", "-af", f"pan=mono|c0=c{ch}", "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
import glob
Z = rd("one-offs/second-channel/ZUFCHO-VVUJIxHRHUU.webm", 1); u = int(3.32 * R); n = int(.46 * R); ref = Z[u:u+n]
S = {"HARVEST": rd(glob.glob("one-offs/second-channel/*HARVEST-*")[0]), "DUAL 5": rd(glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/*DUAL 5-*.mp4")[0]), "RUN": rd(A + "Third YouTube/♐RUN.mp4"), "DDR DONE": rd(A + "Twitter/♐DDR_DONE.mp4")}
fr = np.fft.rfftfreq(n, 1 / R)
def lined(x):
    F = 2 ** 20; c = np.fft.irfft(np.fft.rfft(x, F) * np.fft.rfft(ref, F).conj())[:len(x) - n]; e = np.sqrt(np.convolve(x * x, np.ones(n), "valid")[:len(c)]) + 1e-3; k = int(np.abs(c / e).argmax()); y = np.fft.rfft(x[k:k+n]); r = np.fft.rfft(ref); b = (fr > 150) & (fr < 2500)
    g = np.linspace(-1, 1, 801); q = [abs((y * r.conj() * np.exp(2j * np.pi * fr * s / R))[b].sum()) for s in g]; return np.fft.irfft(y * np.exp(2j * np.pi * fr * g[int(np.argmax(q))] / R), n), k / R, abs((c / e)[k]) / np.linalg.norm(ref)
def st(x): w = np.hanning(1024); return np.array([np.fft.rfft(w * x[i:i+1024]) for i in range(0, n - 1024, 512)]).T
f = np.fft.rfftfreq(1024, 1 / R); L = {k: lined(x) for k, x in S.items()}; z = st(ref); h = st(L["HARVEST"][0])
for k in ("RUN", "DUAL 5", "DDR DONE"):
    y = st(L[k][0]); a = []; w = []
    for lo, hi in zip((150, 300, 500, 800, 1200, 1800), (300, 500, 800, 1200, 1800, 2500)):
        b = (f >= lo) & (f < hi); hh = h[b] * np.vdot(h[b], z[b]) / np.vdot(h[b], h[b]); yy = y[b] * np.vdot(y[b], z[b]) / np.vdot(y[b], y[b]); d = (z[b] - hh).ravel(); a.append((np.vdot(d, (yy - hh).ravel()) / np.vdot(d, d)).real); w.append(np.linalg.norm(yy - z[b]) / np.linalg.norm(d))
    print(f"{k}: found at {L[k][1]:.2f} s, match {L[k][2]:.3f}. Share of ZUFCHO rather than HARVEST, by pitch: " + " ".join("%.2f" % q for q in a) + " | middle %.2f. Distance from ZUFCHO, in units of ZUFCHO to HARVEST: %.2f" % (np.median(a), np.median(w)))
