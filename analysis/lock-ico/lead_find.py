"""Second check, written apart from online.py and without the icon: takes pieces of LOCK's left channel at even times and looks for each one everywhere in a program, forwards and backwards.
  python3 -I -B lead_find.py LOCK.wav-or-video PROGRAM ..."""
import sys, subprocess, numpy as np
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-af", "pan=mono|c0=c0", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout, "<f4"); print("LOCK: %.1f s" % (len(a) / 48000))
N = 6000; hp = lambda v: np.diff(v)
def pieces():
    for t in np.arange(60, 1640, 79):
        best = [a[int(t * 48000) + o:][:32 * N].reshape(-1, 32).mean(1) for o in range(0, 32, 4)]; yield t, best
for f in sys.argv[2:]:
    b = np.frombuffer(open(f, "rb").read(), "u1").astype(np.float32); L = 1 << 24; hits = []
    d = hp(b); F = np.fft.rfft(d, L); c = np.r_[0, np.cumsum(d.astype(float) ** 2)]; e = np.sqrt(np.maximum(c[N - 1:] - c[:-N + 1], 1e4 * 0 + 5e5))
    for t, P in pieces():
        top = (0,)
        for o, p in enumerate(P):
            for way in (1, -1):
                q = np.clip(hp(p[::way]), -.8, .8); q = q - q.mean(); r = np.fft.irfft(F * np.fft.rfft(q, L).conj(), L)[:len(e)] / e / np.linalg.norm(q); i = int(np.abs(r).argmax())
                if abs(r[i]) > abs(top[0]): top = (float(r[i]), i, "backwards" if way < 0 else "forwards", o * 4)
        hits.append((t,) + top)
    print(f.split("/")[-1], len(b), "bytes"); k = [h[2] + h[0] * 1500 for h in hits]; m = np.median([x for x, h in zip(k, hits) if h[3] == "backwards"] or [0])
    for h, x in zip(hits, k): print("  %5d s  likeness %+.2f  at byte %9d  %-9s  off the common line by %+d" % (h[0], h[1], h[2], h[3], x - m))
