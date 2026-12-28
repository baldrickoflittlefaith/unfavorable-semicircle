"""The lead's own check: is BRILL's "A, B, C" the start of the full reading? python3 -B analysis/voice-page/lead_check.py"""
import csv, os, subprocess, numpy as np
V = list(csv.DictReader(open("transcripts/retranscribed.csv", encoding="utf-8"))); R = {r["youtube_id"]: r for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8"))}
rd = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", "11025", "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
abc = [r for r in V if r["title"].startswith("♐BRILL ") and r["transcript"] == "ABC"]; al = [r for r in V if not r["title"].startswith("♐BRILL") and len(r["transcript"]) >= 30]
print("BRILL clips saying A, B, C:", len(abc), "| full readings in the original series:", len(al))
a = rd(R[abc[len(abc)//2]["youtube_id"]]["path"]); f = rd(R[al[len(al)//2]["youtube_id"]]["path"]); print("lengths %.2f s and %.2f s" % (len(a) / 11025, len(f) / 11025))
best = max(((np.corrcoef(a[2000:50000], f[2000 + d:50000 + d])[0, 1], d) for d in range(-1500, 1500)), key=lambda q: q[0]); F = 2 ** 21; t = a[2000:50000]; c = np.fft.irfft(np.fft.rfft(f, F) * np.fft.rfft(t, F).conj())[:len(f) - len(t)]; e = np.sqrt(np.convolve(f * f, np.ones(len(t)), "valid")[:len(c)]) * np.linalg.norm(t); s = c / e; k = int(s.argmax()); s2 = s.copy(); s2[max(0, k - 2000):k + 2000] = 0
print("A, B, C against the start of the reading: %.3f, starting %.3f s into it; best anywhere else %.3f" % (best[0], best[1] / 11025, s2.max()))
