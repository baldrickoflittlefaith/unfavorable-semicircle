"""others.py WORK SCAN.tsv OUT.tsv : test D of CHECKS.txt. SLIM's three states against the whole length of every soundtrack that is not silent, 11,025 samples a second. Needs WORK/SLIM0.s.npy and SLIM1.s.npy (compare.py states)."""
import sys, json, subprocess, time, numpy as np, scipy.fft as sf
W = sys.argv[1]; FS = 11025; RATES = (44100, 48000, 22050, 32000, 24000, 16000, 11025, 8000); SR = 44100
def hp(x, f=20): n = sf.next_fast_len(len(x), real=True); F = sf.rfft(x, n); F[:max(1, int(f*n/FS))] = 0; return sf.irfft(F, n)[:len(x)].astype("f4")
def rs(p, r): c = np.r_[0, np.cumsum(p, dtype="f8")]; n = int(len(p)*FS/r); e = np.interp(np.arange(n+1)*r/FS, np.arange(len(c)), c); return (np.diff(e)*FS/r).astype("f4")
B = 1 << 20; TAIL = 75000; NF = sf.next_fast_len(B+TAIL+10, real=True); PAT = {}
def pattern(n, s):
    for r in RATES: p = hp(rs(s, r)); p -= p.mean(); PAT[n, r] = (len(p), float(p @ p), np.conj(sf.rfft(p, NF)), sf.rfft(p[::-1], NF).conj())
for n in ("SLIM0", "SLIM1"): pattern(n, np.load(f"{W}/{n}.s.npy"))
def run(f, chs, out, flt=None):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"], stdout=subprocess.PIPE); tail = np.zeros((0, 2), "f4"); k0 = 0; R = {}
    while True:
        q = p.stdout.read(4*4*B); new = np.frombuffer(q[:len(q)//16*16], "<i2").astype("f4").reshape(-1, 4, 2).mean(1)/32768; y = np.concatenate([tail, new])
        if len(new) < 100 or len(y) < 30000: break
        for c in chs:
            x = y[:, 0] if c == "L" else y[:, 1] if c == "R" else y.mean(1) if c == "M" else (y[:, 0]-y[:, 1])/2
            if x.std() < 1e-4: continue
            x = hp(x); F = sf.rfft(x, NF); cs = np.r_[0, np.cumsum(x.astype("f8")**2)]; av = cs[-1]/len(x)
            for (n, r), (m, e, G, H) in PAT.items():
                if len(x) < m: continue
                d = np.sqrt(e*np.maximum(cs[m:]-cs[:-m], .1*m*av))
                for bk, K in ((0, G), (1, H)):
                    v = sf.irfft(F*K, NF)[:len(d)]/d; i = int(np.abs(v).argmax()); z = (abs(float(v[i])), round((k0+i)/FS, 4), "up" if v[i] > 0 else "down"); R[c, n, r, bk] = max(R.get((c, n, r, bk), (0,)), z)
        k0 += len(y)-min(TAIL, len(y)); tail = y[-TAIL:]
    p.stdout.close(); p.wait()
    for (c, n, r, bk), v in R.items(): out.write("\t".join(map(str, (f, c, n, r, "backwards" if bk else "forwards", round(v[0], 4), *v[1:])))+"\n")
    out.flush()
if __name__ == "__main__":
    # control, ours: 51,164 numbers of the made-up recording, overloaded, as three states, in its own soundtrack
    a = np.load(W+"/ours_a.npy")*12; t = 100000; c = a[t:t+51164]; pattern("control", (c >= 1).astype("f4")-(c <= -1)); out = open(sys.argv[3], "w"); run(W+"/ours/sound_overloaded1.webm", "L", out); [PAT.pop(k) for k in list(PAT) if k[0] == "control"]; t0 = time.time()
    J = [json.loads(l) for l in open(sys.argv[2])]
    for i, d in enumerate(J):
        ch = [c for c, a in d["ch"].items() if a["quiet"] < a["blocks"] and c in "LR"]
        if ch: run(d["f"], ch, out); print(i, len(J), d["f"].split("/")[-1][:30], round(d["dur"]), "%.0f s" % (time.time()-t0), file=sys.stderr, flush=True)
