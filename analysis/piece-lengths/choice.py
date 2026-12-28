"""choice.py WORK NAME DRIFT SHIFT : where would each rule go at each join, and where did the video go? DRIFT, SHIFT from course.py: true distance - 5,160, and middle of the fade at join 0.
The start of the first window (B) and the advance (D) are not known exactly: both are scanned for EACH rule, on the odd joins; the share of right places is counted on the even joins."""
import sys, numpy as np, joins as J
W, name, dr, sh = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); p, pos, q, D0, r, xs = J.load(name); OV, K = J.OV, 1102; X = 500; F = K+2*X
if len(sys.argv) > 5:                                                                                                            # the rule may have seen the sound before a later change of tone: tilt in dB an octave, or L/H + Hz
    from scipy.fft import rfft, irfft
    for t in [t for t in sys.argv[5].split(",") if t != "none"]:
        f = np.maximum(np.arange(r.shape[1]//2+1)*44100/r.shape[1], 20); g = 1/(1+(f/float(t[1:]))**8)**.5 if t[0] == "L" else 1/(1+(float(t[1:])/f)**8)**.5 if t[0] == "H" else (f/1000)**(float(t)/6.0206)
        r = irfft(rfft(r, axis=1)*g, r.shape[1], axis=1)
    r *= .3/r.std()
if len(sys.argv) > 6: r = r/r.std()*float(sys.argv[6])                                                                           # loudness (rms, full scale 1) when the rule saw it: the rule adds 0.1 to every likeness, so in a quiet sound the middle wins
ks = np.arange(3, len(pos)-4); ks = ks[:: max(1, len(ks)//4000)]
tc = np.round(sh+dr*(ks+1)).astype(int); D0 = D0+dr; A = (pos[ks+1]-OV+tc).astype(int); M0 = pos[ks]+J.n+tc                                   # start of the new piece (with its fade); start of the tail it is laid on
D0 = np.polyfit(ks, A, 1)[0] if abs(np.polyfit(ks, A, 1)[0]-D0) > .3 else D0; B0 = int(np.median(A-ks*D0))-K//2
def tables(rng=None):
    ok = []; C = []; E = []; Cs = []
    for i, k in enumerate(ks):
        b = int(k*D0+B0)-X; m = M0[i] if rng is None else M0[rng[i]]
        if b < 0 or b+F+OV > r.shape[1] or m < 0 or m+OV > r.shape[1] or (r[:, m:m+OV]**2).mean() < 1e-6*(r**2).mean(): continue
        s = r[:, b:b+F+OV]; mid = r[:, m:m+OV]; N = 4096; h = np.arange(OV)*(OV-np.arange(OV))*4/OV**2; S = np.fft.rfft(s, N); c = np.fft.irfft((S*np.conj(np.fft.rfft(mid, N))).sum(0), N)[:F]; c2 = np.fft.irfft((S*np.conj(np.fft.rfft(mid*h, N))).sum(0), N)[:F]
        e = np.r_[0, np.cumsum((s*s).sum(0))]; e = e[OV:OV+F]-e[:F]; ok.append(i); C.append(c); Cs.append(c2); E.append(e)
    return np.array(ok), np.array(C, "f4"), np.array(E, "f4"), np.array(Cs, "f4")
ok, C, E, Cs = tables(); G = C/np.sqrt(np.maximum(E, 1e-9)); Gs = Cs/np.sqrt(np.maximum(E, 1e-9)); LS = 2*C-E
amp = float(np.sqrt((r**2).mean()))                                                                                              # the rule's constant 0.1 is meant for sounds of full scale 1
def pred(rule, B, D, K=K, G=G, Gs=Gs, LS=LS, C=Cs):
    """place in the wide window, for every join"""
    off = np.clip((ks[ok]*D+B).astype(int)-((ks[ok]*D0+B0).astype(int)-X), 0, F-K); i = np.arange(K); w = 1-.25*((2*i-K)/K)**2; base = {"1.6": Gs, "1.4": C, "sox": LS}.get(rule, G); V = np.take_along_axis(base, off[:, None]+i, 1)
    if rule in ("1.7", "1.8", "1.6", "turned"): Z = (V+.1*1)*(w if rule != "turned" else 1/w)
    else: Z = V
    if rule == "1.8": Z = Z.copy(); Z[:, 0] = V[:, 0]
    return off+Z.argmax(1)
want = A[ok]-((ks[ok]*D0+B0).astype(int)-X); hit = lambda a: np.abs(a-want) <= 3; odd = np.arange(len(ok)) % 2 == 1; res = {}
import os
Rg = {"1.7": "SoundTouch 1.7, Audacity 2.0.6 and later", "1.8": "SoundTouch 1.8 to 1.9.2", "1.6": "SoundTouch 1.5, 1.6", "1.4": "SoundTouch 1.4", "plain": "1.7 without preference for the middle", "sox": "SoX's least difference", "turned": "preference turned round", "20 ms": "1.7 with a window of 20 ms"}
print(name, *sys.argv[5:], len(ok), "joins; places used, percentiles 1 5 50 95 99:", np.percentile(want-X, [1, 5, 50, 95, 99]).astype(int))
for rule, lab in list(Rg.items())[:int(os.environ.get("NR", 9))]:
    k_ = 882 if rule == "20 ms" else K; f = "1.7" if rule == "20 ms" else rule; best = (-1,)
    for step, span, dd in ((40, 400, np.arange(-.09, .1, .03)), (8, 40, np.arange(-.02, .021, .01)), (2, 8, np.arange(-.006, .007, .003))):
        c = best[1:] if len(best) > 1 else (B0+(110 if k_ == 882 else 0), D0)
        for D in c[1]+dd:
            for B in c[0]-(D-c[1])*ks.mean()+np.arange(-span, span+1, step):
                s = hit(pred(f, B, D, k_))[odd].mean()
                if s > best[0]: best = (s, B, D)
    P = pred(f, *best[1:], k_); h = hit(P)[~odd]; res[rule] = P; res[rule+"h"] = h; v = P-((ks[ok]*best[2]+best[1]).astype(int)-((ks[ok]*D0+B0).astype(int)-X)); ref = res["1.7h"]; dif = ref.astype(float)-h
    print("  %-44s right in %.3f | behind 1.7 by %.3f +- %.3f | advance %.3f | place 0 named in %.3f; same place as 1.7 in %.3f" % (lab, h.mean(), dif.mean(), dif.std()/len(h)**.5, best[2], (v == 0).mean(), (np.abs(P-res["1.7"]) <= 3).mean()), flush=True)
    if rule == "1.7": keep = best
    if rule in ("1.7", "1.8"): z = v == 0; print("     where the rule names 0 (%d): the video is there in %s" % (z.sum(), "%.2f" % hit(P)[z].mean() if z.any() else "-"))
rng = np.random.default_rng(1).permutation(len(ks)); o2, c, e, cs = tables(rng); g = c/np.sqrt(np.maximum(e, 1e-9)); m = np.isin(o2, ok); w0 = dict(zip(ok, want)); wt = np.array([w0.get(i, -9) for i in o2]); ok = o2
print("  control, tail of another piece: right in %.3f" % (np.abs(pred("1.7", *keep[1:], G=g)-wt) <= 3)[m].mean())
