"""Test 8: do CRIMP's lit frames lie inside its stretches of sound? Run: python3 -B crimp_lit.py [MP4 copy]"""
import subprocess, glob, sys, numpy as np
for f in [glob.glob("one-offs/second-channel/*CRIMP-*.webm")[0]] + sys.argv[1:]:
    v = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-an", "-fps_mode", "passthrough", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, np.uint8).reshape(-1, 2500)
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-vn", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").reshape(-1, 2); n = len(v); l = np.array([np.abs(x[i * 1470:(i + 1) * 1470]).max() if i * 1470 < len(x) else 0 for i in range(n)]) > .005; on = l.copy(); k = np.flatnonzero(l)
    for a, b in zip(k[:-1], k[1:]):
        if b - a < 30: on[a:b] = True
    for lim in (40, 20):
        lit = v.max(1) > lim; same = (lit & on).sum(); r = np.array([(np.roll(lit, k) & on).sum() for k in range(1, n)]); e = lambda b: np.flatnonzero(np.diff(np.r_[0, b.astype(int), 0]))
        print(f"{f.rsplit('.')[-1]}, limit {lim}: {n} frames, {lit.sum()} lit, {on.sum()} with sound; lit frames inside the sound {same} ({same / lit.sum():.1%}); moved by any number of frames at most {r.max()} , at 3 frames {r[2]}, middle {np.median(r):.0f}")
    q = e(on); print("  sound, frames:", [(int(a), int(b)) for a, b in zip(q[::2], q[1::2])]); L = np.flatnonzero(v.max(1) > 40); print("  first and last lit frame in each:", [(int(L[(L >= a - 9) & (L < b + 9)].min()), int(L[(L >= a - 9) & (L < b + 9)].max()) + 1, int(((L >= a - 9) & (L < b + 9)).sum())) if ((L >= a - 9) & (L < b + 9)).any() else None for a, b in zip(q[::2], q[1::2])])
