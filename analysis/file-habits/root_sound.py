"""root_sound.py: is ROOT's sound a LOCUS soundtrack? At 4 kHz, four 60-second pieces of ROOT are searched for within 5 seconds of the same time in every LOCUS sound, at the
same speed, upright or upside down. 1 = same wave. -> root_sound.txt    Run: nice python3 -I analysis/file-habits/root_sound.py"""
import csv, subprocess
import numpy as np
def pcm(p, t, d): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(t), "-i", p, "-map", "0:a:0", "-ac", "1", "-ar", "4000", "-t", str(d), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
R = {r["item"]: r["path"] for r in csv.DictReader(open("analysis/file-habits/files.tsv"), delimiter="\t") if r["work"] in ("LOCUS", "ROOT", "BRINE", "GOLDEN")}
root = next(p for k, p in R.items() if "ROOT" in k); T = (600, 6000, 14000, 24000); out = open("analysis/file-habits/root_sound.txt", "w"); a = [pcm(root, t, 60) for t in T]
for k, p in sorted(R.items()):
    if "LOCUS" not in k: continue
    z = []
    for t, x in zip(T, a):
        y = pcm(p, t - 5, 70); x = x - x.mean(); y = y - y.mean(); M = 1 << 19; c = np.fft.irfft(np.fft.rfft(y, M) * np.conj(np.fft.rfft(x, M)), M)[:len(y) - len(x)]
        e = np.sqrt(np.maximum(np.convolve(y ** 2, np.ones(len(x)), "valid")[:len(c)], 1e-12) * (x @ x)); q = c / e; i = np.abs(q).argmax(); z.append("%.3f at %+.3f s" % (q[i], i / 4000 - 5))
    print(k, " | ".join(z), file=out, flush=True)
