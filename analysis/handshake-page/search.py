"""Every copy of the handshake at normal speed, in every different sound we hold. From the project folder:
  OMP_NUM_THREADS=1 nice python3 -B analysis/handshake-page/search.py PART PARTS > OUT      (PART of PARTS: 0 2 and 1 2 run it in two processes)
Inputs: analysis/sound-files/items.tsv, one file for each different sound (its first-channel noises lie in a work folder: analysis/work-folder.sh), and the two joined files of DEPTH's clips.
Template: ZUFCHO's right side. First part 2.81-3.21 s, second part 3.23-3.79 s, and the end of the first part, 2.98-3.21 s. 4 kHz, 100-1900 Hz. 1 = identical, sign ignored.
One line a file and channel: for each template the best match forwards and its time, then the best match with the template played backwards; then every place over 0.6."""
import sys, glob, subprocess, numpy as np
R = 4000; N = 1 << 18
def bp(x): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / R); F[(f < 100) | (f > 1900)] = 0; return np.fft.irfft(F, len(x))
def dec(p, rate, ch):
    o = ["-f", "s16le", "-ar", rate, "-ac", ch] if p.endswith(".s16") else []
    return subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", *o, "-i", p, "-map", "0:a:0", "-ar", str(R), "-ac", "2", "-f", "s16le", "-"], stdout=subprocess.PIPE)
z = bp(np.frombuffer(dec(glob.glob("one-offs/second-channel/ZUFCHO*")[0], "", "").stdout.read(), np.int16).reshape(-1, 2)[:, 1].astype(float))
T = [z[int(a * R):int(b * R)] for a, b in ((2.81, 3.21), (3.23, 3.79), (2.98, 3.21))]; T += [t[::-1] for t in T]; U = [np.conj(np.fft.rfft(t / np.sqrt(t @ t), N)) for t in T]; M = max(map(len, T))
L = [l.rstrip("\n").split("\t") for l in open("analysis/sound-files/items.tsv")]; J = [(x[5], x[1], x[2], x[6]) for x in L if float(x[3]) > .6] + [("DEPTH joined " + str(i), "", "", p) for i, p in enumerate(sorted(glob.glob("one-offs/twitter/depth-joined/*")))]
for n, rate, ch, p in J[int(sys.argv[1])::int(sys.argv[2])]:
    P = dec(p, rate, ch); B = np.zeros((2, 6)); W = np.zeros((2, 6)); H = [[], []]; tail = np.zeros((0, 2)); at = 0; same = True; sec = 0
    while True:
        b = P.stdout.read((N - len(tail)) * 4); new = np.frombuffer(b, np.int16).reshape(-1, 2).astype(float); x = np.r_[tail, new]; sec += len(new) / R
        if len(new) == 0 or len(x) < M + 1: break
        same &= bool(np.array_equal(x[:, 0], x[:, 1]))
        for c in range(1 if same else 2):
            y = x[:, c]
            if y.std() < 1: continue
            y = bp(y); Y = np.fft.rfft(y, N); cs = np.r_[0, np.cumsum(y * y)]; fl = cs[-1] / len(y) * .02
            for h, u in enumerate(U):
                m = len(T[h]); q = np.abs(np.fft.irfft(Y * u, N)[:len(y) - m + 1]) / np.sqrt(cs[m:] - cs[:-m] + fl * m); k = int(q.argmax())
                if q[k] > B[c, h]: B[c, h], W[c, h] = q[k], (at + k) / R
                while h < 3 and q[k] > .6: H[c].append(f"{'first second end'.split()[h]} {(at + k) / R:.2f} s {q[k]:.2f}"); q[max(0, k - 1500):k + 1500] = 0; k = int(q.argmax())
        keep = min(len(x), M); at += len(x) - keep; tail = x[-keep:]
    for c in range(1 if same else 2): print(f"{n[:40]}\t{sec:.0f}\t{'both' if same else 'LR'[c]}\t" + "\t".join(f"{B[c, h]:.2f} at {W[c, h]:.2f}" for h in range(3)) + "\t" + "\t".join(f"{v:.2f}" for v in B[c, 3:]) + "\t" + "; ".join(sorted(set(H[c]), key=lambda s: float(s.split()[1]))[:120]), flush=True)
