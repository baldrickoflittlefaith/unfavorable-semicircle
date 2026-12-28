"""sound_figures.py VALUES EXAMPLE : drawings and clips of the worked example in GOLDEN's sound. VALUES: folder of analysis/golden-source/final.py; EXAMPLE: folder of example.py.
Shows only the public sentence "This network connection does not exist." (run 17468, 4:53:06) and the first nine bytes of 10 record heads: mark, length, number.   nice PY -B analysis/golden-page/sound_figures.py VALUES EXAMPLE"""
import subprocess, sys, numpy as np
sys.path.insert(0, "analysis/shorter-pages"); from kit import sheet, font, BG, INK, DIM, ORANGE, BLUE, GREEN
G, E = sys.argv[1:3]; O = "analysis/golden-page/"; R, FS = 171.485, 4410.; FF = 27.292180; PP = FS/FF; ADV = PP*PP/516; PINK = "#e58ad0"; COL = [BLUE, ORANGE, GREEN, PINK]
S = "This network connection does not exist."; g, i0 = "17468", 6303
s = np.load(G+"/src_%s.npz" % g); f = np.load(G+"/f_%s.npz" % g); X = np.load(G+"/low.npy", mmap_mode="r"); st = np.arange(len(s["o"]))*ADV+s["o"]; p = float(f["p"]); t = lambda q: (q+p)/R*FS
V = f["v"][i0:i0+78]
def text(d, x, y, w, c=INK, n=36, a="ls"): d.text((x, y), w, font=font(n), fill=c, anchor=a)
def line(d, x, y, c, w=5): d.line(list(zip(x, y)), fill=c, width=w, joint="curve")
# 1 four pieces, as heard and laid back
def cost(k): return max(np.ptp(X[int(s["c"][j]*FS):int(s["c"][j]*FS+PP)]) for j in range(k, k+4))
a = np.flatnonzero((st > t(i0)) & (st+4*PP < t(i0+78))); k0 = 0; k0 = int(max(a, key=lambda k: np.ptp(X[int(s["c"][k]*FS):int(s["c"][k+3]*FS+PP)])/100-2*np.ptp(s["o"][k:k+4])))
im, d = sheet(1010); u = np.arange(0, PP, 1.); z = [np.interp(s["c"][k0+j]*FS+u, np.arange(int(s["c"][k0+j]*FS)-2, int(s["c"][k0+j]*FS)+400), X[int(s["c"][k0+j]*FS)-2:int(s["c"][k0+j]*FS)+400]/100) for j in range(4)]
text(d, 20, 48, "As heard: four pieces, one after another"); lo, hi = min(map(min, z)), max(map(max, z)); Y = lambda v, y0, h: y0+h-(v-lo)/(hi-lo)*h; x1 = 960/(4*PP)
for j in range(4):
    line(d, 20+(j*PP+u)*x1, Y(z[j], 120, 230), COL[j]); text(d, 20+(j+.5)*PP*x1, 410, str(j+1), COL[j], 40, "ms")
    if j: d.line([20+j*PP*x1, 80, 20+j*PP*x1, 370], fill="#555555", width=2)
q = st[k0:k0+4]-st[k0]; x2 = 960/(q[3]+PP); text(d, 20, 500, "Moved back until the waves agree")
for j in range(4):
    m = (u > .07*PP) & (u < .96*PP); line(d, 20+(q[j]+u[m])*x2, Y(z[j][m], 550, 280), COL[j], 13-3*j); y = 880+34*j; d.line([20+q[j]*x2, y, 20+(q[j]+PP)*x2, y], fill=COL[j], width=8); text(d, 20+q[j]*x2-14 if j else 20+(q[j]+PP)*x2+14, y+12, str(j+1), COL[j], 34, "rs" if j else "ls")
im.save(O+"fig-pieces.png", optimize=True); print("fig-pieces.png", im.size, "pieces from %.3f s; each later one begins %s ms after the one before" % (s["c"][k0], np.round(np.diff(q)/FS*1000, 1)))
# 2 values
n = 24; im, d = sheet(1060); y = (s["y"]-1.25)/.966; x = lambda v: 60+v*37.5; H = lambda b: 620-b*3.9; text(d, 20, 48, "The wave, and the numbers that make it")
for b in (0, 50, 100): d.line([60, H(b), 990, H(b)], fill="#3a3a3a", width=2); text(d, 50, H(b)+12, str(b), DIM, 30, "rs")
c = np.arange(-4, n*10-4)/10; line(d, x(c), H(np.interp(t(i0+c), np.arange(len(y)), y)), "#bdbdbd", 6)
for k in range(n):
    on = k % 2 == 0; r = 10 if on else 8; d.ellipse([x(k)-r, H(V[k])-r, x(k)+r, H(V[k])+r], fill=ORANGE if on else BLUE)
    if on and S[k//2] != " ": text(d, x(k), H(V[k])-22, S[k//2], ORANGE, 40, "ms")
for q0, w, col in ((730, "Letter", INK), (800, "Read", ORANGE), (870, "Right", DIM)): pass
text(d, 20, 720, "Letter numbers as read", ORANGE); text(d, 20, 890, "Right numbers", INK)
for k in range(0, n, 2): text(d, x(k), 780, "%d" % round(V[k]), ORANGE, 36, "ms"); text(d, x(k), 950, str(ord(S[k//2])), INK, 36, "ms"); text(d, x(k), 1010, S[k//2] if S[k//2] != " " else "–", INK, 40, "ms")
im.save(O+"fig-values.png", optimize=True); print("fig-values.png", im.size, "read:", *np.round(V[:n:2]).astype(int), "| right:", *[ord(k) for k in S[:n//2]], "| zeros at most %.1f" % V[1::2].max(), "| whole sentence, letters: exact %d, off by 1 %d, 2 %d, 3 %d" % tuple((abs(np.round(V[::2])-[ord(k) for k in S]) == j).sum() for j in range(4)))
# 3 record heads
sys.argv = ["x", G]; sys.path.insert(0, "analysis/golden-source"); from records import heads
v = np.load(G+"/f_00828.npz")["v"]; h = [q for q, _ in heads(v)][:10]; im, d = sheet(840); XX = [90, 165, 235, 295, 400, 475, 535, 595, 720]
for a, w, c in ((190, "Mark", BLUE), (497, "Length", GREEN), (720, "Number", ORANGE), (900, "Counted", DIM)): text(d, a, 50, w, c, 38, "ms")
for r, q in enumerate(h):
    yy = 120+r*74; [text(d, XX[m], yy, "%d" % round(v[q+m]), BLUE if m < 4 else GREEN if m < 8 else ORANGE, 38, "ms") for m in range(9)]; text(d, 900, yy, str(80+r), DIM, 38, "ms")
im.save(O+"fig-records.png", optimize=True); print("fig-records.png", im.size, "distances", *np.diff(h), "numbers", *np.round(v[np.array(h)+8]).astype(int))
# 4 clips: the stretch three times, and both four times as fast
e = np.load(E+"/example.npz"); b = np.interp(np.arange(0, len(e["laid"]))/44100, np.arange(len(e["laid"]))/44100, e["laid"])/128-1
def soft(w, a=.012): w = w-w.mean(); k = int(a*44100); r = np.ones(len(w)); r[:k] = np.linspace(0, 1, k); r[-k:] = r[:k][::-1]; w = w*r; return w/np.abs(w).max()*.9
def clip(n, L):
    o = np.concatenate([q for w in L for q in (soft(w), np.zeros(22050))]).astype("<f4"); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "-", "-map_metadata", "-1", "-b:a", "128k", O+n], input=o.tobytes(), check=True); print(n, "%.2f s" % (len(o)/44100))
A = e["sound"]; clip("sound-as-heard.mp3", [A]*3); clip("sound-laid-back.mp3", [b]*3); clip("sound-both-fast.mp3", [A[::4]]*3+[b[::4]]*3)
