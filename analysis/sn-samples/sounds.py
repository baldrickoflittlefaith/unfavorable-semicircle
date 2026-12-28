"""sounds.py BE|BR : cut every soundtrack of the series into single sounds where the spectrum jumps, then group repeats at normal speed as waves.
Writes sounds-XX.tsv: track, side, start, length, group, and groups-XX.tsv: one example of each group."""
from engine import *
from fast import Lib, score_fast
from scipy.ndimage import uniform_filter1d
TH = .4
def cutup(x, sr):
    """[(start, length)] in s. Boundaries: the spectrum of the 30 ms after differs from the 30 ms before."""
    hop = sr // 200; n = int(sr * .02); y = np.asarray(x, np.float32) / 32000; m = (len(y) - n) // hop; win = np.hanning(n).astype(np.float32); f = np.fft.rfftfreq(n, 1 / sr); top = 2300 if sr == 8000 else 14000
    ed = np.unique(np.searchsorted(f, np.r_[0, np.geomspace(100, top, 24)])); S = np.empty((m, len(ed) - 1), np.float32)
    for a in range(0, m, 8192):
        b = min(m, a + 8192); F = np.abs(rfft(np.lib.stride_tricks.sliding_window_view(y[a * hop:(b - 1) * hop + n], n)[::hop] * win, axis=1)) ** 2; S[a:b] = np.add.reduceat(F, ed[:-1], axis=1)[:, :len(ed) - 1]
    L = np.sqrt((S.sum(1)) * 2 / n / (win ** 2).sum()); D = np.log10(S + 1e-5 * n); k = 6; C = np.cumsum(np.r_[np.zeros((1, D.shape[1])), D], 0); nov = np.zeros(m, np.float32); i = np.arange(k, m - k); nov[i] = np.abs((C[i + k] - C[i]) - (C[i] - C[i - k])).mean(1) / k
    pk = [j for j in np.flatnonzero((nov > TH) & (nov == np.array([nov[max(0, q - 8):q + 9].max() for q in range(m)])))]; e = [0] + pk + [m]; out = []; quiet = 0
    for a, b in zip(e[:-1], e[1:]):
        if np.sqrt((L[a:b] ** 2).mean()) < .003: quiet += b - a; continue
        out.append((a * hop / sr + n / 2 / sr, (b - a) * hop / sr))
    return out, quiet * hop / sr
def limits(x, sr, t, l):
    """What to compare: d seconds starting 12 ms in, below fA. fA = where 97% of the sound's energy (above 40 Hz) lies below."""
    y = np.asarray(x[int(t * sr):int((t + l) * sr)], float); F = np.abs(np.fft.rfft((y - y.mean()) * np.hanning(len(y)))) ** 2; f = np.fft.rfftfreq(len(y), 1 / sr); F[f < 40] = 0; c = np.cumsum(F); fA = float(f[np.searchsorted(c, .97 * c[-1])]) if c[-1] > 0 else 0
    fA = float(np.clip(fA * 1.1, 1000, 2300 if sr == 8000 else 10000)); d = min(500 / fA, l - .024); return d, fA
class Library:
    """The examples kept so far, in chunks of about 20 s, each a Track."""
    def __init__(s, sr): s.sr = sr; s.ch = []; s.where = []; s.recent = []
    def add(s, y, tag):
        if not s.ch or len(s.ch[-1][0]) > 20 * s.sr: s.ch.append([np.zeros(s.sr // 20, np.float32), None]); s.where.append([]); s.recent.insert(0, len(s.ch) - 1)
        c = s.ch[-1]; s.where[-1].append((len(c[0]) / s.sr, tag)); c[0] = np.r_[c[0], np.asarray(y, np.float32), np.zeros(s.sr // 20, np.float32)]; c[1] = Lib(c[0], s.sr, 0)
    def find(s, T, fA, stop=.6, q=1.):
        b = (0., -1)
        for i in list(s.recent):
            sc, p = score_fast(T, q, fA, s.ch[i][1])
            if sc > b[0]: w = [g for t, g in s.where[i] if t <= p + .002]; b = (sc, w[-1] if w else s.where[i][0][1])
            if b[0] >= stop: s.recent.remove(i); s.recent.insert(0, i); break
        return b
def pieces(x, sr, t, l):
    d, fA = limits(x, sr, t, l); n = 1 if l < 2 * d + .1 else 2 if l < 4 * d else 3
    return d, fA, [t + .012 + z * (l - d - .024) for z in np.linspace(0, 1, n)]
if __name__ == "__main__":
    s = sys.argv[1]; keys = [k for k in files() if k[:2] == s]; L = Library(SR[s]); out = open(f"{H}/sounds-{s}.tsv", "w"); gr = open(f"{H}/examples-{s}.tsv", "w"); n = 0; tot = {}
    for k in keys:
        x = load(k)
        for c in (0, 1):
            r, q = cutup(x[:, c], SR[s]); st = np.zeros(3)                                # seconds: repeat, new, too short
            for t, l in r:
                d, fA, ps = pieces(x[:, c], SR[s], t, l)
                if d * fA < 120: st[2] += l; out.write(f"{k}\t{'LR'[c]}\t{t:.3f}\t{l:.3f}\tshort\t0\n"); continue
                f = [L.find(template(x[:, c], SR[s], p, d, fA), fA) for p in ps]; w = min(f)
                if w[0] < .6:
                    L.add(x[int(t * SR[s]):int((t + l) * SR[s]), c], n); gr.write(f"{n}\t{k}\t{'LR'[c]}\t{t:.3f}\t{l:.3f}\t{d:.4f}\t{fA:.0f}\n"); g = n; n += 1; st[1] += l
                else: g = w[1]; st[0] += l
                out.write(f"{k}\t{'LR'[c]}\t{t:.3f}\t{l:.3f}\t{g}\t{w[0]:.2f}\n")
            print(f"{k} {'LR'[c]}: {len(r)} sounds; silent {q:.1f} s, repeats {st[0]:.1f} s, new {st[1]:.1f} s, too short {st[2]:.1f} s; examples so far {n}", flush=True); out.flush(); gr.flush()
