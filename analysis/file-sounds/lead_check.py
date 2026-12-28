"""lead_check.py WORK : a separate check that shares no code with measure.py. The average spectrum of the first 63 minutes, blocks of 2^17. Loudness (dB over the neighbourhood) at 44,100/N for N = 9 to 100, against the same at 199 wrong rates (0.3% to 3% off).
A file with equal records stands out at the true rate only."""
import sys, subprocess, pathlib, numpy as np
P = pathlib.Path(__file__).resolve().parents[2]; W = sys.argv[1]; N = 1 << 17; w = np.hanning(N)
def spec(f, ch):
    q = subprocess.Popen(["ffmpeg","-nostdin","-v","error","-threads","1","-t","3800","-i",f,"-map","0:a:0","-ar","44100","-f","f32le","-"], stdout=subprocess.PIPE); S = np.zeros(N//2+1); k = 0
    while True:
        b = np.frombuffer(q.stdout.read(N*4*ch), "<f4")
        if len(b) < N*ch: break
        for x in b.reshape(-1, ch).T:
            if x.std() > 1e-3: S += np.abs(np.fft.rfft(w*(x-x.mean())/x.std()))**2; k += 1
    q.stdout.close(); q.wait(); return 10*np.log10(S/max(k, 1)+1e-9), k
def at(L, R):
    v = []
    for n in range(9, 101): i = int(round(R/n*N/44100)); v.append(L[i-1:i+2].max()-np.median(L[i-90:i+91]))
    return np.sort(v)[-12:].mean()                                      # the 12 strongest of the 92: a file uses only some record sizes
rates = 1+np.r_[np.linspace(.003, .03, 100), -np.linspace(.003, .03, 99)]
T = [(l.rstrip("\n").split("\t")) for l in open("../depth-elsewhere/list.tsv")]; want = ("FORM 0", "FORM 1", "FORM 2", "CRIMP", "RECOVER", "PORT", "GEN", "SQEN", "BRINE 15", "CULLET", "LOCUS 12", "HARVEST", "GOLDEN", "DUAL 0", "BROAD 0", "JALVINSACH", "HOLDOUT", "LIMIT", "SLIM 0", "BERING", "WINGSET", "LONE", "LOCK-", "49999", "RATE", "BELT 0")
for i, d, c, _, f in T:
    n = f.split("/")[-1]
    if any(n.lstrip("♐⊕ ").startswith(k) or k in n for k in want) and "docs" not in f:
        L, k = spec(str(P/f), int(c))
        if k: a = at(L, 44100); o = np.array([at(L, 44100*r) for r in rates]); print(f"{n[:34]:34s} blocks {k:4d} | true rate {a:5.1f} dB | wrong rates middle {np.median(o):.1f}, best {o.max():.1f} | {'stands out' if a > o.max() else '-'}", flush=True)
for i in ("libraries0_8", "libraries1_8", "fonts1_8", "databases0_8"): L, k = spec(f"{W}/real/{i}.m4a", 1); a = at(L, 44100); o = np.array([at(L, 44100*r) for r in rates]); print(f"our control {i:22s} blocks {k:4d} | true rate {a:5.1f} dB | wrong rates middle {np.median(o):.1f}, best {o.max():.1f} | {'stands out' if a > o.max() else '-'}")
