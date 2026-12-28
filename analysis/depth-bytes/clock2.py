"""clock2.py: A and B again with CHANGE 1 of CHECKS.txt.  nice PYTHON -B clock2.py > clock2.txt"""
from clock import *; import warnings; warnings.filterwarnings("ignore")
def lines2(ps, N=1 << 22):
    S = [0, 0, 0]; big = max(map(len, ps)); step = max(1, N//(4*big)); i0, i1 = int(450*N/(2*R)), int(12300*N/(2*R))
    for p in ps:
        for j, y in enumerate(waves(p)): Y = np.abs(sf.rfft(y-y.mean(), N)[i0:i1:step])**2; S[j] = S[j]+Y/np.median(Y)
    f = np.arange(i0, i1, step)*2*R/N; k = (f >= 500) & (f <= 12000); return f[k], [(s/median_filter(s, 301, mode="nearest"))[k] for s in S]
def report2(name, ps, true=None):
    f, L = lines2(ps); e = edge(ps); w = max(.4, 1.5*R/max(map(len, ps))); o = [f"{name:46s} edge {e[0]:3.0f} dB at {e[1]:5.0f}"]; c = False
    for n, l in zip(("b1", "b2", "b3"), L):
        i = int(np.argmax(l)); nx = min(l[np.abs(f/b-np.round(f/b))*b > w].max() for q in range(1, int(f[i]/500)+1) for j in (1, 2, 4, 8) for b in [f[i]/q/j] if b > 6*w); y = l[i] >= 3*nx
        o.append(f"{n} {f[i]:8.2f} x{l[i]:5.0f}, next {nx:4.0f}{' CLOCK' if y else ''}")
        if true: c |= y and abs(f[i]/(true/8)-round(f[i]/(true/8)))*true/8 < w
    g = bool(true and e[0] >= 20 and .90 <= e[1]/(true/2) <= 1.02); print(" | ".join(o), "|", ("found by "+" and ".join([x for x, v in (("CLOCK", c), ("EDGE", g)) if v]) if c or g else "MISSED") if true else "", flush=True); return c or g
if __name__ == "__main__":
    a = load(WAV); d = a[1]-a[0]/G; sl = lambda x, S: [x[int(p*R):int(q*R)] for p, q in S]; t = load(T5).mean(0); t = t[int(.1*R):int(21*R)]
    report2("W  BRINE 0 WAV, recording alone, 5.7 s", sl(d, ON)); report2("W0 same subtraction, hiss only", sl(d, OFF)); report2("T  574016, 20.9 s", [t]); report2("T  574016, first 5.7 s", [t[:int(5.7*R)]]); report2("D  DEPTH, 28 cuts", [cut(k) for r in RUNS for k in r]); report2("D  DEPTH, all 100 cuts", [cut(k) for k in range(1, 101)])
    report2("BRINE 0 WAV, left, hiss only", sl(a[0], OFF), 5000); x = load(next((P/"one-offs/second-channel").glob("♐HARVEST-*.webm")), 3000, 60)[0]; report2("HARVEST, 5.7 s", sl(x, [(1, 2.55), (20, 21.55), (40, 42.6)]), 5000)
    x = load(next((P/"one-offs/first-channel").glob("♐LOCK-*.mkv")), 600, 60); report2("LOCK left, 20.9 s", [x[0][R:R+len(t)]], 5000); report2("LOCK right, 20.9 s", [x[1][R:R+len(t)]], 650); report2("CULLET, 20.9 s", [load(P/"one-offs/ot-channel/♐♐CULLET.mp4", 3000, 60)[0][R:R+len(t)]], 300)
    prog = np.frombuffer(open("/usr/bin/bash", "rb").read()[200000:600000], "u1")/128.-1
    for part, rates in (("rates seen before", (1000, 2205, 3000, 5000, 8000)), ("NEW rates", (1300, 2600, 3700, 6000, 7000))):
        n = 0; print("== OURS,", part)
        for r in rates:
            m = int(len(t)/R*r)+2; own = sf.irfft(sf.rfft(t)[:m//2+1], m)*m/len(t); own = np.round(own/np.abs(own).max()*127)/128
            for kind, v in (("574016 as 8-bit values", own), ("program bytes", prog[:m])):
                for how in (held, band): n += report2(f"OURS {kind}, {r}, {how.__name__}", [aac(.7*how(v, r, len(t)))], r)
        print("found", n, "of 20")
    print("== real voice (the reading of A to Z and 0 to 9)"); v = load(P/"analysis/voice-page/full-reading.mp3", ch=1)[0]
    for k in range(4):
        x = v[int(k*15*R):][:len(t)//2]; x = x[:len(x)//2*2]; n = len(x); report2(f"voice {k+1} as it is", [x]); report2(f"OURS voice {k+1} slowed twice", [sf.irfft(np.pad(sf.rfft(x), (0, n+1-(n//2+1))), 2*n)]); report2(f"OURS voice {k+1} low-passed at 2,500", [low(x, 2500)])
