"""planted.py SIDE : part 4 of CHECKS.txt. Pieces of five known sounds planted beneath the voice at odd speeds, coded, and searched for from the start in the source's own file."""
from engine import *; import sys, tempfile, time
side = sys.argv[1]; S = SIDE[side]; ci = S["c"]; X = dec(LOCK, 2, 0, 62); G = lambda n: sorted(glob.glob("one-offs/**/*"+n+"*", recursive=True))
SRC = [("LOCK left", LOCK, 0), ("LOCK right", LOCK, 1), ("HARVEST", G("♐HARVEST")[0], 0), ("GOLDEN", G("♐GOLDEN")[0], 0), ("N_ BRILL", G("♐N_ BRILL")[0], 0)]
rng = np.random.default_rng(20261224 + (side == "left")); lev = [rms(bp(X[p:q, ci], S["lo"], S["hi"])) for p, q in PAUSES]; lev = float(np.sqrt(np.mean(np.square(lev)))); pk = np.abs(X[:, ci]).max()
READ = glob.glob("archive-org/first-channel-clips/original/*100453-*.mp4")[0]; V = dec(READ, 1); LET = dict(L=(19.68, 21.58, 312843, 3.2276), O=(25.19, 27.24, 139524, 2.5596), C=(3.45, 5.43, 1281601, 4.8484), K=(17.86, 19.76, 685021, 5.2726)); LG = dict(L=.7889, O=.6809, C=4.4450, K=1.9461)
B0, B1 = int(26.215*SR), int(33.88*SR); good = 0; tried = 0
for si, (nm, f, c) in enumerate(SRC):
    full = store(f, c); L = len(full)/RS
    for j in range(4):
        s = float(np.exp(rng.uniform(np.log(1/8), np.log(8)))); rev = (si+j) % 2; drawn = 0; Tl = (35514/SR if side == "right" else (B1-B0)/SR)
        while True:
            drawn += 1; t0 = float(rng.uniform(1, L-Tl*s-1)) if L-Tl*s > 3 else None
            if t0 is None: break
            if nm.startswith("LOCK") and t0 < 34.2 and t0+Tl*s > 26: continue
            a = int(t0*RS); n = int(Tl*s*RS); seg = full[a:a+n].astype(float); t = np.arange(int(Tl*SR))/SR*s*RS; pad = np.r_[np.zeros(100), seg, np.zeros(100)]; F = np.fft.rfft(pad); fr = np.fft.rfftfreq(len(pad), 1/RS); F *= (fr < min(7900, 23000*s)); pad = np.fft.irfft(F, len(pad)); h = np.interp(t+100, np.arange(len(pad)), pad)
            if rev: h = h[::-1]
            h = bp(h, S["lo"]/2, 20000); z = bp(h, S["lo"], S["hi"])
            if rms(z) > 1e-3 or drawn > 60: break
        if t0 is None: print(f"{nm:10} s {s:.3f}: source too short, not made"); continue
        if si*4+j < int(sys.argv[2] if len(sys.argv) > 2 else 0): continue   # case already done in an earlier run that broke off
        h = np.tile(h, 12)[:B1-B0] if side == "right" else np.r_[h, np.zeros(B1-B0)][:B1-B0]; h = h*lev/rms(z); Y = X[20*SR:40*SR].copy(); o = 20*SR; Y[B0-o:B1-o] = 0; Y[B0-o:B1-o, ci] = h
        for ch, (c0, c1, lag, g) in LET.items():
            v = V[int(c0*SR):int(c1*SR)]; p = int(c0*SR)+lag-o; e = min(p+len(v), B1-o); Y[p:e] += (g if side == "right" else LG[ch])*v[:e-p, None]
        Y = np.clip(Y, -pk, pk)
        with tempfile.TemporaryDirectory(dir=W) as d:
            subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "2", "-i", "-", "-c:a", "libopus", "-b:a", "128k", d+"/a.webm"], input=Y.astype("f4").tobytes(), check=True); D = dec(d+"/a.webm", 2)
        XX = np.zeros((62*SR, 2)); m = min(len(D), 42*SR); XX[o:o+m] = D[:m]; tt = time.time(); pcs = pieces(XX[:, ci], S, side); np_ = len(pcs)
        src = None; hits = []; top = {}
        CH = 900
        CACHE.clear(); lo_ = max(0, (t0//CH-2)*CH)
        for b in np.arange(lo_, min(max(L-1, 1), lo_+5*CH), CH):   # up to 1.25 hours of the source, with the place among them
            hh, tp = sieve(np.array(full[int(b*RS):int((b+CH+12)*RS)]), RS, S, pcs, base=float(b)); hits += hh
            for z_, v_ in tp.items():
                if v_[0] > top.get(z_, (0,))[0]: top[z_] = v_
        tr = [h_ for h_ in sorted(hits, reverse=True) if h_[3] % np_ < np_-1]; bdec = max(top.get(np_-1, (0,))[0], top.get(2*np_-1, (0,))[0]); btop = max([v_[0] for z_, v_ in top.items() if z_ % np_ != np_-1]+[0])
        res = None; win = windows(XX[:, ci], S, side); seen = []
        for h_ in ranked([(v_, t_, s_, z_ % np_, 0, int(z_ >= np_)) for v_, t_, s_, z_ in tr], np_, S, side):
            r_ = h_[5]
            seen.append((h_[2], h_[1], r_)); reach = 1. if side == "right" else 9.; a_ = max(0, h_[1]-reach*h_[2]); q_ = full[int(a_*RS):int((h_[1]+(reach+1)*h_[2])*RS)].astype(float); x_ = refine(q_, RS, S, win, h_[1], h_[2], r_, base=a_)
            if x_ and (res is None or x_[0] > res[0]): res = x_+(r_,)
        okv = False
        if res: pl = [v_[1] for v_ in res[2].values() if v_[0] >= .7]; okv = res[0] >= .7 and abs(np.log(res[1]/s)) < .005 and res[3] == rev and sum(t0-.2*s <= p_ <= t0+Tl*s+.2*s for p_ in pl) >= 2
        if res and not okv and res[0] >= .7 and abs(np.log(res[1]/s)) < .005 and res[3] == rev:   # another place that sounds the same?
            tq = []; a_ = max(0, t0-.3*s); reg = full[int(a_*RS):int((t0+Tl*s+.3*s)*RS)].astype(float); r1 = min(RS, 6*S["hi"]/s)
            def low(u): m = int(round(len(u)*r1/RS)); F = np.fft.rfft(u)[:m//2+1]; return np.fft.irfft(F*resp(np.fft.rfftfreq(m, len(u)/RS/m)[:len(F)]*s, S), m)
            rg = low(reg)
            for v_ in res[2].values():
                b_ = v_[1]-(S["T"]*s if rev else 0); u = low(full[max(0, int((b_-.2*s)*RS)):int((b_+(S["T"]+.2)*s)*RS)].astype(float)); e_ = int(.2*s*r1); u = u[e_:len(u)-e_]; c = np.correlate(rg, u, "valid"); cs = np.r_[0, np.cumsum(rg**2)]; tq.append(float(np.abs(c/np.sqrt((cs[len(u):]-cs[:-len(u)])*(u@u)+1e-20)).max()))
            okv = sum(x >= .95 for x in tq) >= 2; print("   found place against the planted place:", np.round(tq, 2))
        a_ = max(0, t0-.3*s); x_ = refine(full[int(a_*RS):int((t0+Tl*s+.3*s)*RS)].astype(float), RS, S, win, t0, s, rev, base=a_, span=.003); truth = x_[0] if x_ else 0; seen_n = globals().get("seen_n", 0)+int(truth >= .7 and res is not None and res[0] >= truth-.02)
        same = res and res[0] >= .7 and abs(np.log(res[1]/s)) < .005 and not okv; tried += 1; good += int(okv)
        print(f"{nm:10} s {s:.3f} {'backwards' if rev else 'forwards '} at {t0:8.1f} s (draw {drawn}) at its own place {truth:.2f}; sieve best {btop:.2f}, decoy {bdec:.2f} | second look: speed {res[1] if res else 0:.4f}, pauses {sorted([(round(float(v_[0]), 2), round(float(v_[1]), 1)) for v_ in res[2].values()], reverse=True) if res else None} -> {'FOUND' if okv else 'speed right, another place' if same else 'MISSED'} ({time.time()-tt:.0f} s)", flush=True)
print("found", good, "of", tried, "| cases in which the search shows at least the likeness of the true place (so that a low best result would exclude them):", seen_n)
