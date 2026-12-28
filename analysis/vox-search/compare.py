"""compare.py WORK HARVESTBYTES [states|sweep|usual|join] : tests E and F of CHECKS.txt. HARVESTBYTES = work folder of analysis/harvest-bytes/run.sh (num.npy, err.npy). WORK holds adpcm.so."""
import sys, pathlib, numpy as np, scipy.fft as sf, time
W, HB = sys.argv[1], sys.argv[2]; what = sys.argv[3];  P = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(P/"analysis/slim-right")); sys.argv0 = sys.argv; sys.argv = ["x", W]
from words16 import wave, M, halves, dec, smooth, cut, join, solve
def states(w, k):
    v = w[::M]; off = (k+2) % 4; Q = v[off:]; Q = Q[:len(Q)//4*4].reshape(-1, 4); r0 = np.array([-82.5+90.9*np.cos(np.pi/2*(j+off-k)) for j in range(4)]).clip(-128.7); return (np.abs(Q-r0).max(1) < 12).astype("f4")-(np.ptp(Q, axis=1) < 9)
def harvest():
    h = np.load(HB+"/num.npy", mmap_mode="r"); e = np.load(HB+"/err.npy")[:, 0] < 1.5; ok = np.repeat(e, 625)[:len(h)]; s = [((h[:, c] >= 32512).astype("f4")-(h[:, c] <= -32512))*ok for c in (0, 1)]; return {"left": s[0], "right": s[1], "sum": (s[0]+s[1])/2}, h, ok
def hp(x, fs, f=20): n = sf.next_fast_len(len(x), real=True); F = sf.rfft(x, n); F[:max(1, int(f*n/fs))] = 0; return sf.irfft(F, n)[:len(x)].astype("f4")
def red(x, d): return x[:len(x)//d*d].reshape(-1, d).mean(1)
def rs(p, fs, r):
    """pattern of r numbers a second -> fs a second, by mean over each step"""
    c = np.r_[0, np.cumsum(p, dtype="f8")]; n = int(len(p)*fs/r); e = np.interp(np.arange(n+1)*r/fs, np.arange(len(c)), c); return (np.diff(e)*fs/r).astype("f4")
class Long:
    def __init__(s, x, fs, most): s.n = sf.next_fast_len(len(x)+most, real=True); s.x = hp(x, fs); s.F = sf.rfft(s.x, s.n); s.c = np.r_[0, np.cumsum(s.x.astype("f8")**2)]; s.m = s.c[-1]/len(x); s.fs = fs
    def like(s, p, back=False):
        p = hp(p, s.fs); p = p-p.mean(); p = p[::-1].copy() if back else p; m = len(p); k = sf.irfft(s.F*np.conj(sf.rfft(p, s.n)), s.n)[:len(s.x)-m+1]; e = s.c[m:]-s.c[:-m]; k = k/np.sqrt((p @ p)*np.maximum(e, .3*m*s.m)); i = int(np.abs(k).argmax()); return i, float(k[i])
if what == "states":
    for nm in ("SLIM 0", "SLIM 1"):
        w, k = wave(nm); s = states(w, k); np.save(f"{W}/{nm.replace(' ', '')}.s.npy", s); print(nm, len(s), "numbers; top, lowest, between", [round(float((s == q).mean()), 3) for q in (1, -1, 0)], "clock place", k)
    S, h, ok = harvest(); print("HARVEST: readable", round(float(ok.mean()), 3), {c: [round(float((s[ok] == q).mean()), 3) for q in (1, -1)] for c, s in S.items() if c != "sum"})
    t = int(np.flatnonzero(np.convolve(ok[::625], np.ones(82), "valid") >= 78)[0])*625+3000; v = np.array(h[t:t+51164, 0]); w = cut(smooth(dec(halves(v)))); s = states(w, 2); true = (v >= 32512)*1.-(v <= -32512); print("control, ours: HARVEST's left numbers from place", t, "states read back the same", round(float((s[:len(true)] == true[:len(s)]).mean()), 3)); np.save(W+"/control.s.npy", s); np.save(W+"/control.t.npy", t)
if what in ("sweep", "usual"):
    S, h, ok = harvest(); D = 32 if what == "sweep" else 4; fs = 44100/D; X = {n: np.load(f"{W}/{n}.s.npy") for n in ("control", "SLIM0", "SLIM1")}; t0 = time.time(); true = int(np.load(W+"/control.t.npy"))/44100
    speeds = np.exp(np.arange(np.log(.25), np.log(4), .001)) if what == "sweep" else np.array([a/b for a in (48000, 44100, 32000, 24000, 22050, 16000, 11025, 96000, 88200) for b in (44100,)])
    for c, s in S.items():
        l = Long(red(s, D), fs, int(60000/fs*fs/.24/D)+10)
        for n, p in X.items():
            if n == "control" and (c == "right"): continue
            if "only" in sys.argv0 and n not in sys.argv0: continue
            R = []; pc = [p[j*8192:(j+1)*8192] for j in range(6)] if what == "sweep" else [p]
            for v in speeds:
                if n == "control" and abs(np.log(v)) > .1: continue
                for b in (False, True):
                    r = [l.like(rs(q, fs, 44100*v), b) for q in pc]; R.append((v, b, r))
            if what == "usual": print(c, n, " ".join("%.4f: %+.3f at %.2f s (backwards %+.3f);" % (R[i][0], R[i][2][0][1], R[i][2][0][0]/fs, R[i+1][2][0][1]) for i in range(0, len(R), 2)), flush=True); continue
            hb = max(abs(q[1]) for v, b, r in R if b for q in r); hf = max((abs(q[1]), v, j, q[0]/fs) for v, b, r in R if not b for j, q in enumerate(r)); best = {}
            for v, b, r in R:
                z = np.array([q[0]/fs-(-1 if b else 1)*j*8192/44100/v for j, q in enumerate(r)]); m = max(int((np.abs(z-a) < .05).sum()) for a in z); t = float(np.median(z[np.abs(z-z[np.argmax([(np.abs(z-a) < .05).sum() for a in z])]) < .05])); k = np.mean([abs(q[1]) for q in r]); best.setdefault(b, []).append((m, round(k, 3), round(float(v), 4), round(t, 2)))
            print(c, n, "highest piece %.3f (speed %.4f, piece %d, at %.2f s), backwards %.3f | most pieces in one line, forwards" % (*hf, hb), sorted(best[False], reverse=True)[:3], "backwards", sorted(best[True], reverse=True)[:3], "| true place of control %.2f" % true if n == "control" else "", "| %.0f s" % (time.time()-t0), flush=True)
if what == "join":
    from edge import raw; f = 71.25; E = {}
    for nm in ("SLIM 0", "SLIM 1"):
        x = raw(nm); sr = 4410; m = int(8*sr/f); o = []
        for k in range(0, len(x)-m, m):
            s = x[k:k+m]; t = np.arange(k, k+m)/sr*2*np.pi*f; ok = s > -115
            if s.max() > 20 or s.max() < 0 or not .3 < ok.mean() < .8: continue
            A = np.c_[np.ones(ok.sum()), np.cos(t[ok]), np.sin(t[ok])]; c, *_ = np.linalg.lstsq(A, s[ok], rcond=None)
            if (s[ok]-A@c).std() < 1.5: o.append(np.degrees(np.arctan2(c[2], c[1])))
        a = np.degrees(np.angle(np.exp(1j*np.radians(o)).mean())); L = len(x)/sr; E[nm] = (a, L, (L*f*360) % 360); print(nm, "phase of the tone at 0 s: %.2f degrees (spread %.2f), length %.4f s" % (a, np.std(o), L), "turns", round(L*f, 3))
    for a, b in (("SLIM 0", "SLIM 1"), ("SLIM 1", "SLIM 0"), ("SLIM 0", "SLIM 0")): d = (E[a][0]-E[a][2]-E[b][0]+180) % 360-180; print("end of", a, "carried on to", b, "misses by %.1f degrees" % d)
    A, B = (np.load(f"{W}/SLIM{n}.s.npy") for n in (0, 1)); z = lambda v: v-v.mean()
    for bk in (0, 1):
        for n, (a, b) in (("SLIM 0 over SLIM 1", (A, B)), ("SLIM 0 over itself", (A, A)), ("SLIM 1 over itself", (B, B))):
            q = z(b[::-1] if bk else b); p = z(a); k = 1 << 17; c = sf.irfft(sf.rfft(p, k)*np.conj(sf.rfft(q, k)), k); m = np.arange(k); m = np.where(m > k//2, m-k, m); one = lambda v: np.r_[0, np.cumsum(v.astype("f8")**2)]; ov = []; sa, sb = one(p), one(q)
            for i in range(k):
                d = m[i]; i0, i1 = max(0, d), min(len(p), len(q)+d)
                if i1-i0 >= 2000 and not (n.endswith("itself") and not bk and abs(d) < 2000): ov.append((c[i]/np.sqrt((sa[i1]-sa[i0])*(sb[i1-d]-sb[i0-d])+1e-9), int(d), i1-i0))
            r = max(ov); print(n, "backwards" if bk else "forwards", "highest likeness of the overlap %.3f at shift %d (%d numbers)" % r)
