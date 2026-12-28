"""check.py : checks for the page CLEAN, on the eight saved videos. Needs numpy, Pillow and ffmpeg. Run from the project folder: nice python3 -B analysis/clean-page/walk/check.py > analysis/clean-page/walk/check.txt
 1 the picture on the page against the frames; order of the colours   2 are frames repeated at a regular distance?   3 the soundtracks bit for bit   4 the right-hand text to its end"""
import glob, hashlib, itertools, subprocess, numpy as np
from PIL import Image
V = [glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/*CLEAN %d-*" % i)[0] for i in range(8)]
out = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", *a, "-"], capture_output=True).stdout
A = [np.frombuffer(out("-i", f, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo"), np.uint8).reshape(-1, 50, 50, 3)[:, 10:40, 10:40].mean((1, 2)) for f in V]
print("1. frames in each video:", [len(a) for a in A], "together", sum(map(len, A)))
R, filled = [], 0
for a in A:
    pos = np.floor((np.arange(len(a)) + .5) * 31 / 30).astype(int); g = np.full(32768, -1); ok = pos < 32768; g[pos[ok]] = np.flatnonzero(ok); filled += (g < 0).sum(); R.append(a[np.maximum.accumulate(g)])
R = np.concatenate(R).reshape(512, 512, 3); G = np.asarray(Image.open("analysis/pictures-study/gallery/clean-512x512.png").convert("RGB")).astype(float)[::2, ::2]
print("   64 rows of 512 from each video at 31 to 30; pixels filled with the one before:", filled, "of", 512 * 512)
for p in itertools.permutations(range(3)): print("   colours in the order", "".join("RGB"[k] for k in p), "mean difference from the page's picture %.2f of 255" % abs(G[:, :, list(p)] - R).mean())
def beat(B):
    d = np.abs(np.diff(B, axis=0)).max(1); l = B.max(1) > 40; s = ((d < 4) & l[1:] & l[:-1]).astype(float); s -= s.mean(); P = abs(np.fft.rfft(s)) ** 2 / (s ** 2).sum(); fr = np.fft.rfftfreq(len(s)); j = np.argmax(P * (fr > 1 / 200)); return P[j], 1 / fr[j]
B = np.concatenate(A)[160000:]; at = np.arange(31, len(B), 31)
print("2. lit frames equal to the one before, frame 160,000 on: strongest beat %.0f times the average, every %.2f frames" % beat(B)); print("   control, every 31st frame doubled by us: %.0f times, every %.2f frames" % beat(B[np.insert(np.arange(len(B)), at, at - 1)]))
print("3. soundtracks:", [hashlib.md5(out("-i", f, "-map", "0:a:0", "-f", "f32le")).hexdigest()[:6] for f in V])
print("   right channel alone:", [hashlib.md5(out("-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c1", "-f", "f32le")).hexdigest()[:6] for f in V])
t = "stabilitory...gold..." * 96 + "...testing..."; text = "".join(t + "no_results" * (i % 7 == 0) for i in range(147)); print("4. the 147 blocks: %d characters" % len(text)); text += "stabilitory...gold..." * 40; b = np.array([ord(c) for c in text], float)
for n in (0, 1, 2):
    x = np.frombuffer(out("-i", V[n], "-map", "0:a:0", "-af", "pan=mono|c0=c1", "-f", "f32le"), "<f4").astype(float); F = np.fft.rfft(x); F[np.fft.rfftfreq(len(x), 1 / 44100) > 150] = 0; v = 128 + 128 * np.fft.irfft(F, len(x))[129::147]
    c, s = max((np.corrcoef(v[s:s + 299000], b[:299000])[0, 1], s) for s in range(180, 226)); p = [np.corrcoef(v[s + a:s + a + 1500], b[a:a + 1500])[0, 1] for a in range(0, 297001, 1500)]
    print("   CLEAN %d: text starts at character %d (%.2f s); likeness of the first 299,000 characters %.4f, of its pieces of 5 s %.4f at least" % (n, s, (s * 147 + 129) / 44100, c, min(p)))
    print("     the ten places before it:", v[s - 10:s].round(1).tolist()); print("     the end:", " ".join("%s=%.0f" % (text[k], v[s + k]) for k in range(299055, 299076)), "| 't' of the last \"stabilit\" is character %d of the text, at %.2f s" % (299069, ((s + 299068) * 147 + 129) / 44100), "| silent from %.2f s" % ((np.flatnonzero(abs(v - 128) > 5)[-1] * 147 + 129) / 44100))
