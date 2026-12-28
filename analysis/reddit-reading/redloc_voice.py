"""T4: characters of the usual voice at REDLOC's end and at 4:05. nice PYTHON -B analysis/reddit-reading/redloc_voice.py > analysis/reddit-reading/redloc_voice.txt"""
import subprocess, sys, numpy as np
sys.path.insert(0, "tools"); import transcribe as T
known = T.templates()
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", "one-offs/second-channel/REDLOC-xYmtkMeqjxk.webm", "-map", "0:a:0", "-ar", "4000", "-f", "f32le", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout, np.float32).astype(float)
Q = np.exp(np.linspace(np.log(.5), np.log(2), 17))
def scan(a, b):
    out = []
    for name, s in (("forwards", x[int(a * 4000):int(b * 4000)]), ("backwards", x[int(a * 4000):int(b * 4000)][::-1])):
        for q in Q:
            y = np.interp(np.arange(0, len(s) - 1, q), np.arange(len(s)), s); n = 14 * 4000
            for k in range(0, max(1, len(y) - 4000), 10 * 4000):
                keep = T.sound; T.sound = lambda *_: y[k:k + n]
                try: h, _ = T.hear(None, known)
                finally: T.sound = keep
                for r, c, t in h[:12]:
                    w = (k / 4000 + t) * q; out.append((round(r, 2), c, name, round(float(q), 2), round(float(a + w if name == "forwards" else b - w), 1)))
    return sorted(out, reverse=True)
print(len(x) / 4000, "s"); print("control, one letter each at 0:25 to 0:45:")
c = scan(25, 45); best = {}
for h in c: best.setdefault(h[1], h)
print("  ", sorted(best.values(), reverse=True)[:12]); print("   the letters of REDLOCK:", [best.get(l) for l in "REDLOCK"])
r = [scan(a, a + 20)[0] for a in range(60, 240, 18)]; print("ten other passages of 20 s, best of each:", r)
for nm, a, b in (("4:00 to 4:12", 240, 252), ("the last 25 seconds", len(x) / 4000 - 25, len(x) / 4000)): print(nm, scan(a, b)[:8])
