"""fend_a_control.py WORK: do the mirror images in FEND's faint sound need more than the Vorbis format?
   nice python3 -B analysis/text-pages/fend_a_control.py WORK > analysis/text-pages/fend_a_control.txt     (from the project folder; numpy and ffmpeg)
Written before the first run: 2 s of zeros with lone samples of one 16-bit step (+1 or -1) at random places, 200,000 zeros after it, are saved as Vorbis at
four settings and read back. MIRROR = a piece of 1,024 samples, played backwards, is found within 0.4 s of its place with a likeness of 0.9 or more.
If at least one setting keeps the sound and gives mirrors, the format alone explains them. If none does, nothing follows. The same measure for FEND 0."""
import glob, subprocess, sys, numpy as np
W = sys.argv[1]; V = "archive-org/unfavorablesemicircle_201912/youtube2/"
def dec(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, "<f4")[:90000].astype(float)
def mirrors(y, name):
    out = []; live = 0
    for a in range(0, len(y) - 1024, 512):
        p = y[a:a + 1024][::-1]
        if p.std() < 1e-7: continue
        live += 1; p = p - p.mean(); lo = max(0, a - 17640); z = y[lo:a + 18664]; q = np.lib.stride_tricks.sliding_window_view(z, 1024); sd = np.std(q, 1); r = np.abs(q @ p) / (sd * p.std() * 1024 + 1e-30); r[sd < 1e-7] = 0; j = int(r.argmax()); out.append((round(float(r[j]), 3), (a + lo + j + 1023) / 2))
    v = np.array(out) if out else np.zeros((1, 2)); hit = v[v[:, 0] >= .9]
    print("%-34s pieces with sound %3d, mirrored at 0.9 or more %3d, best %.3f | highest value %.2f steps, not zero %.3f | centres %s" % (name, live, len(hit), v[:, 0].max(), np.abs(y).max() * 32768, (y != 0).mean(), sorted(set(hit[:, 1].tolist()))[:12]))
mirrors(dec(glob.glob(V + "*FEND 0-*")[0]), "FEND 0")
r = np.random.default_rng(1); s = np.zeros(288200, "<i2"); k = np.sort(r.choice(88200, 40, replace=False)); s[k] = r.choice([-1, 1], 40); s.tofile(W + "/clicks.s16"); print("lone steps made at:", k.tolist())
for q in (0, 3, 6, 10):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", "44100", "-ac", "1", "-i", W + "/clicks.s16", "-c:a", "libvorbis", "-q:a", str(q), W + "/c%d.ogg" % q], check=True); mirrors(dec(W + "/c%d.ogg" % q), "lone steps, Vorbis quality %d" % q)
