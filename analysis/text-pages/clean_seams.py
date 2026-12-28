"""clean_seams.py: where CLEAN's right channel breaks its loop of 21 characters, and what stands on each side of a break.
   nice python3 -B analysis/text-pages/clean_seams.py > analysis/text-pages/clean_seams.txt     (from the project folder; numpy and ffmpeg)
Steps: decode the right channel of CLEAN 0 (44,100 samples a second), remove everything above 150 Hz, keep one height for every 147 samples
(300 characters a second), turn heights into bytes (128 + 128 x height). Then follow the loop: at each place, which of its 21 characters fits best."""
import glob, subprocess, sys, numpy as np
f = glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/*CLEAN %s-*.webm" % (sys.argv[1] if len(sys.argv) > 1 else 0))[0]
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c1", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
F = np.fft.rfft(x); F[np.fft.rfftfreq(len(x), 1 / 44100) > 150] = 0; low = np.fft.irfft(F, len(x)); print("samples", len(x))
W = "...stabilitory...gold"; B = np.array([ord(c) for c in W]); on = np.flatnonzero(np.abs(low) > .1); print("sound from %.4f s to %.4f s" % (on[0] / 44100, on[-1] / 44100))
def look(a, n=2100):
    """the sampling instant, 0 to 146, at which n characters from sample a fit the loop best, and the phase"""
    best = (9e9,)
    for d in range(0, 147, 7):
        v = 128 + 128 * low[a + d:a + d + 147 * n:147][:n]
        for s in range(21):
            r = np.sqrt(np.mean((v - np.roll(B, -s)[np.arange(len(v)) % 21]) ** 2))
            if r < best[0]: best = (r, d, s)
    return best
# phase of the loop as a continuous quantity, in characters: from the strongest harmonic (3 per loop) and the first
v = 128 + 128 * low; t = np.arange(len(v)); step = 147
def phase(a, n=2):
    """position in the loop, in samples, of the piece of n loops that starts at sample a (template: the average loop)"""
    seg = v[a:a + 3087 * n].reshape(n, 3087).mean(0); c = np.fft.irfft(np.fft.rfft(seg - seg.mean()) * np.conj(np.fft.rfft(T - T.mean())), 3087); i = int(c.argmax()); return i, c[i] / (np.std(seg) * np.std(T) * 3087)
a0 = on[0] + 3087 * 4; T = v[a0:a0 + 3087 * 40].reshape(40, 3087).mean(0)
P = []; A = range(on[0], on[-1] - 6174, 441)
for a in A: i, r = phase(a, 1); P.append(((i + a) % 3087, r))
P = np.array(P); d = (np.diff(P[:, 0]) + 1543) % 3087 - 1543
good = P[:, 1] > .98; print("pieces %d, like the loop at 0.98 or more: %.3f" % (len(P), good.mean()))
runs = []; i = 0; ix = np.flatnonzero(good)
for j in ix:
    if runs and abs((P[j, 0] - runs[-1][2] + 1543) % 3087 - 1543) < 30: runs[-1][1] = j
    else: runs.append([j, j, P[j, 0]])
runs = [r for r in runs if r[1] - r[0] > 40]; print("stretches with one steady phase:", len(runs))
for r in runs[:8] + runs[-3:]: print("   from %.3f s to %.3f s, phase %6.1f samples = %.3f characters" % (A[r[0]] / 44100, A[r[1]] / 44100, r[2], r[2] / 147))
js = np.array([(b[2] - a[2]) % 3087 for a, b in zip(runs, runs[1:])]) / 147; print("change of phase at each break, characters:", np.round(np.sort(js), 2)[[0, len(js) // 4, len(js) // 2, 3 * len(js) // 4, -1]])
st = np.array([A[r[0]] for r in runs]); print("breaks apart, characters: middle %.2f, smallest %.2f, largest %.2f, first to last / number %.3f" % (np.median(np.diff(st)) / 147, np.diff(st).min() / 147, np.diff(st).max() / 147, (st[-1] - st[1]) / 147 / (len(st) - 2)))
np.save(sys.argv[2], low) if len(sys.argv) > 2 else None
