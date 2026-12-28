"""sides_and_repeats.py: steps P and R of CHECKS.txt and the exact edges in the WAV.  nice PYTHON -B sides_and_repeats.py > sides_and_repeats.txt"""
from ruler import *; E = P/"analysis"
print("== exact edges, BRINE 0's WAV, unfiltered difference"); prev = None
A = load(E/"depth-order2/56-64-38-60-50-joined.mp3", ch=1)[0]
for u, w in ((33.2, 36.), (104.6, 107.4), (134., 137.9)):
    y = d[int(u*R):int(w*R)]; fl = np.abs(y[:R//3]).max(); i = np.flatnonzero(np.abs(y) > 5*fl); z = y[i[0]:i[-1]]; o, l = place(z[2205:-2205], A, 40, 1200); o -= 2205; pk = np.abs(y).max()
    print(f"on {u+i[0]/R:.4f} off {u+i[-1]/R:.4f} s; floor {20*np.log10(fl/pk):.0f} dB under the peak; first 1 ms reaches {np.abs(z[:44]).max()/pk:.3f}, last 1 ms {np.abs(z[-44:]).max()/pk:.3f} of the peak; wave at the first edge {z[0]/pk:+.3f}, last {z[-1]/pk:+.3f}; on the ruler {o/R:.4f} to {(o+len(z))/R:.4f}", "" if prev is None else f"; step {(o/R-prev)*1000:+.2f} ms; ruler's loudness in between {np.abs(A[int(prev*R):int(o)]).max()/np.abs(A).max() if o > prev*R+1 else 0:.3f} of its peak"); prev = (o+len(z))/R
print("== P: recording on the left / on the right; hiss 1/G =", round(1/G, 4)); acc = []
for n, v, u, w in (("BRINE 3", 3, 130.80, 133.90), ("BRINE 0 1st", "w", 33.90, 35.35), ("BRINE 0 2nd", "w", 105.27, 106.72), ("BRINE 0 3rd", "w", 134.71, 137.18), ("BRINE 2", 2, 104.72, 110.04), ("BRINE 7", 7, 84.00, 89.34), ("BRINE 8", 8, 98.77, 105.45), ("BRINE 9", 9, 174.65, 177.62)):
    x = a if v == "w" else load(video(v)); i, m = int(u*R), int((w-u)*R); f = lambda q: bp(q*np.hanning(m), 40, 180); L, Q = x[0], x[1]; D_ = f(Q[i:i+m]-L[i:i+m]/G); e = D_@D_; al = f(L[i:i+m])@D_/e; r = al/(al/G+1)
    rs = [t_ for t_ in np.linspace(3, 176-(w-u), 40) if t_+w-u < u-1 or t_ > w+1]; er = [f(L[int(q*R):int(q*R)+m])@D_/e for q in rs]; s = np.std([(al+q)/((al+q)/G+1) for q in er]); acc.append((r, s)); print(f"{n:12s} {r:.4f} +- {s:.4f}   = right {1/r:.3f} times louder")
r, s = np.array(acc).T; W = 1/s**2; print(f"weighted mean {(r*W).sum()/W.sum():.4f} +- {W.sum()**-.5:.4f}; difference from 1/G: {((r*W).sum()/W.sum()*G-1)*100:+.2f}%, {((r*W).sum()/W.sum()-1/G)/W.sum()**-.5:+.1f} errors; the hiss: {20*np.log10(G):.3f} dB")
print("== R: events"); S = {"574016": t[int(.1*R):int(21*R)], "18-82-30-97-13-68": load(E/"depth-elsewhere/clips/18-82-30-97-13-68-joined.mp3", ch=1)[0], "76-54-39-34": load(E/"depth-elsewhere/clips/76-54-39-34-joined.mp3", ch=1)[0], "56-64-38-60-50": A, "11-47": load(E/"depth-elsewhere/clips/11-47-joined.mp3", ch=1)[0]}
ev = []; gaps = []; h = 441
for n, x in S.items():
    x = x/np.percentile(np.abs(x), 99.9); y = bp(x, 180, 1500); k = len(y)//h; l = 10*np.log10(uniform_filter1d((y[:k*h].reshape(k, h)**2).mean(1), 5)+1e-12); lim = np.percentile(l, 98)-12; on = l > lim; q = np.flatnonzero(np.diff(np.r_[0, on, 0])); q = [list(z) for z in q.reshape(-1, 2)]; m = []
    for z in q:
        if m and z[0]-m[-1][1] < 8: m[-1][1] = z[1]
        else: m.append(z)
    m = [z for z in m if z[1]-z[0] >= 12]; st = [z[0]/100 for z in m]; quiet = np.percentile(l, 10)-np.percentile(l, 98); gaps.append(np.diff(st)); out = []
    for z in m:
        p = []; c = 2048
        for j in range(z[0]*h, max(z[0]*h+1, z[1]*h-c), h): g = np.abs(sf.rfft(y[j:j+c]*np.hanning(len(y[j:j+c])), 16384)); f = np.arange(len(g))*R/16384; b = (f > 180) & (f < 1000); p.append(f[b][np.argmax(g[b])])
        out.append((z[0]/100, (z[1]-z[0])/100, np.median(p), 12*np.log2(np.mean(p[-3:])/np.mean(p[:3])))); ev.append((n, z[0]/100, y[z[0]*h:z[1]*h], np.median(p)))
    print(f"{n}: {len(m)} events; quietest tenth {quiet:.0f} dB under the loudest; start, length (s), pitch (Hz), glide (semitones):", "; ".join(f"{p[0]:.2f} {p[1]:.2f} {p[2]:.0f} {p[3]:+.0f}" for p in out))
g = np.concatenate(gaps); print(f"start to start, {len(g)}: middle {np.median(g):.3f} s, spread {g.std():.3f} ({100*g.std()/np.median(g):.0f}%), {np.round(np.sort(g), 2)}"); pt = np.array([e[3] for e in ev]); print(f"pitch: middle {np.median(pt):.0f} Hz, from {pt.min():.0f} to {pt.max():.0f}"); best = []
for i in range(len(ev)):
    for j in range(i):
        x, y = sorted((ev[i][2], ev[j][2]), key=len); m = len(x)//2*0+len(x); y = np.pad(y, (m//4, m//4)); N = sf.next_fast_len(len(y)+m); c = sf.irfft(sf.rfft(y, N)*np.conj(sf.rfft(x, N)), N)[:len(y)-m+1]; q = np.r_[0, np.cumsum(y*y)]; best.append((float((c/np.sqrt((q[m:]-q[:-m])*(x@x)+1e-12)).max()), ev[i][0], ev[i][1], ev[j][0], ev[j][1]))
best.sort(reverse=True); print("likeness of any two events:", len(best), "pairs, highest", [(round(b[0], 2),)+b[1:] for b in best[:4]], "middle", round(best[len(best)//2][0], 2))
ctx = lambda n, st, L: bp(S[n]/np.percentile(np.abs(S[n]), 99.9), 180, 1500)[max(0, int((st-.3)*R)):int((st+.3)*R)+L]
def bestlike(x, y): x, y = sorted((x, y), key=len); m = len(x); y = np.pad(y, (m//3, m//3)); N = sf.next_fast_len(len(y)+m); c = sf.irfft(sf.rfft(y, N)*np.conj(sf.rfft(x, N)), N)[:len(y)-m+1]; q = np.r_[0, np.cumsum(y*y)]; return float((c/np.sqrt((q[m:]-q[:-m])*(x@x)+1e-12)).max())
ln = {(e[0], round(e[1], 2)): len(e[2]) for e in ev}; hi = [b for b in best if b[0] >= .9]; print(len(hi), "pairs of 0.9 or more; with 0.3 s more on both sides:", [round(bestlike(ctx(b[1], b[2], ln[(b[1], round(b[2], 2))]), ctx(b[3], b[4], ln[(b[3], round(b[4], 2))])), 2) for b in hi])
lg = [b for b in best if min(ln[(b[1], round(b[2], 2))], ln[(b[3], round(b[4], 2))]) >= .2*R]; print("both 0.2 s or more:", len(lg), "pairs, highest", round(lg[0][0], 2), [round(bestlike(ctx(b[1], b[2], ln[(b[1], round(b[2], 2))]), ctx(b[3], b[4], ln[(b[3], round(b[4], 2))])), 2) for b in lg[:3]], "with 0.3 s more")
print("== low notes that don't change (the hum)")
for n, x in list(S.items())[:4]+[("BRINE 0 WAV 3rd", d[int(134.7*R):int(137.2*R)]), ("BRINE 0 WAV, hiss only", d[int(160*R):int(162.5*R)])]:
    F = np.abs(sf.rfft(x*np.hanning(len(x)), 1 << 21))**2; f = np.arange(len(F))*R/(1 << 21); k = (f > 30) & (f < 180); F, f = F[k], f[k]; o = []; w = 2*R/len(x)
    for _ in range(4): i = np.argmax(F); o.append((round(float(f[i]), 2), round(float(10*np.log10(F[i])), 0))); F[np.abs(f-f[i]) < max(2, 2*w)] = 1e-30
    print(f"{n:22s}", o)
x = S["574016"]; print("574016, the strongest line at 45 to 65 Hz and 130 to 150 Hz in steps of 3 s:", [tuple(round(float((lambda f, F: f[np.argmax(np.where((f > u) & (f < w), F, 0))])(np.arange((1 << 19)+1)*R/(1 << 20), np.abs(sf.rfft(x[i:i+3*R]*np.hanning(3*R), 1 << 20)))), 2) for u, w in ((45, 65), (130, 150))) for i in range(0, 17*R+1, 3*R)])
print("== BRINE 0's copy of sound 50 against DEPTH's, dB, 100 Hz steps, 0 = 200 to 800 Hz; in brackets DEPTH's own level")
c = cut(50); w = d[int(134.65*R):int(137.25*R)]; m = int(.8*R); s_, z, i = max((lambda pl: (pl[1], z, int(round(pl[0]))))(place(w[z:z+m], c)) for z in range(0, len(w)-m, int(.1*R))); h_ = np.hanning(m); X, Y = np.abs(sf.rfft(w[z:z+m]*h_))**2, np.abs(sf.rfft(c[i:i+m]*h_))**2; f = np.arange(len(X))*R/m; lev = lambda S, u, v: 10*np.log10(S[(f >= u) & (f < v)].mean()); b0 = lev(X, 200, 800)-lev(Y, 200, 800)
print(", ".join(f"{u}: {lev(X, u, u+100)-lev(Y, u, u+100)-b0:+.0f} ({lev(Y, u, u+100)-lev(Y, 200, 800):.0f})" for u in range(1500, 3500, 100)))
