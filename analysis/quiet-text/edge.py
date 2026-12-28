"""edge.py LIST OUT.tsv [--only NAMEPART ...] : step C. In stretches of 20 s, on L, R, L+R and L-R: a flat band of low pitches that ends suddenly, as values joined smoothly have.
For every edge f from 5 to 4,000 Hz: DROP = level just below less level just above (0.75-0.96 f against 1.04-1.3 f, middle values in dB); FLAT = largest difference between four parts of the band from 0.08 f to 0.96 f."""
import sys, subprocess, numpy as np, pathlib
P = pathlib.Path(__file__).resolve().parents[2]; SR = 9600; L = 20; N = SR*L; E = np.exp(np.arange(np.log(5), np.log(4000), .01)); DROP, FLAT = 15., 6.
def sides(a):
    if len(a) == 1 or np.abs(a[0]-a[1]).max() < 1e-6: return {"one": a[0]}
    return {"L": a[0], "R": a[1], "M": (a[0]+a[1])/2, "S": (a[0]-a[1])/2}
def edges(x):
    n = len(x); p = np.abs(np.fft.rfft((x-x.mean())*np.hanning(n)))**2; f = SR/n; out = []
    g = np.exp(np.arange(np.log(.35), np.log(4790), .02)); i = np.maximum((g/f).astype(int), 1); q = np.add.reduceat(p, i)[:-1]/np.diff(i).clip(1); q = 10*np.log10(q+1e-30); lg = np.log(g[:-1])      # mean power in steps of 2% in pitch
    md = lambda a, b, e: np.array([np.median(q[max(0, k):max(1, l)]) for k, l in zip(np.searchsorted(lg, np.log(a*e)), np.searchsorted(lg, np.log(b*e)))])
    lo = md(.75, .96, E); hi = md(1.05, 1.3, E); parts = np.stack([md(.08, .2, E), md(.2, .4, E), md(.4, .7, E), lo]); return lo-hi, np.ptp(parts, 0)
if __name__ == "__main__":
    a = sys.argv[1:]; only = a[a.index("--only")+1:] if "--only" in a else []; o = open(a[1], "w"); print("id\tside\tstart\tedge\trate if 0.95\tdrop dB\tflat dB\tname", file=o)
    if "--flat" in a: FLAT = float(a[a.index("--flat")+1])
    for l in open(a[0], encoding="utf-8"):
        i, d, ch, _, f = l.rstrip("\n").split("\t"); ch = min(int(ch), 2)
        if only and not any(s in f for s in only): continue
        p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(P/f), "-map", "0:a:0", "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE); t = 0
        while True:
            b = p.stdout.read(N*4*ch)
            if len(b) < SR*4*ch: break
            X = np.frombuffer(b[:len(b)//(4*ch)*4*ch], "<f4").reshape(-1, ch).T
            for s, x in sides(X).items():
                if np.abs(x-x.mean()).max() < 1e-9: continue
                dr, fl = edges(x.astype(float)); dr = np.where(fl <= FLAT, dr, -99); k = dr.argmax()
                if dr[k] >= DROP: print(i, s, t, "%.1f" % E[k], "%.1f" % (E[k]*2/.95), "%.1f" % dr[k], "%.1f" % fl[k], f.split("/")[-1][:50], sep="\t", file=o)
            t += L
        p.wait(); o.flush()
