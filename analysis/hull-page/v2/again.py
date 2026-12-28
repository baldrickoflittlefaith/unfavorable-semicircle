"""again.py MP4 : test A of CHECKS.txt. The main figures of the page once more, from the video files. Shares no code with measure.py.
MP4 is the file HULL.mp4 of the archive of 2023, folder "Second YouTube"; the WebM is the one in one-offs/second-channel. Run from the project folder: OMP_NUM_THREADS=1 nice PYTHON -B analysis/hull-page/v2/again.py MP4   (numpy, ffmpeg)"""
import sys, glob, subprocess, numpy as np
R, FS = 1829.725, 44100; rng = np.random.default_rng(1)
FILES = {"WebM": glob.glob("one-offs/second-channel/*HULL*.webm")[0], "MP4": sys.argv[1]}
ff = lambda f, *a: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, *a, "-"], capture_output=True, check=True).stdout
def slide(s, t):
    n = 1 << int(np.ceil(np.log2(len(s)+len(t)))); t = t-t.mean(); L = len(t); c = np.fft.irfft(np.fft.rfft(s, n)*np.fft.rfft(t, n).conj(), n)[:len(s)-L+1]; a = np.r_[0, np.cumsum(s)]; q = np.r_[0, np.cumsum(s*s)]; return c/np.sqrt(np.maximum((q[L:]-q[:-L])-(a[L:]-a[:-L])**2/L, 1e-6)*(t@t))
def wave(b, g=1.):
    """bytes to sound at 44,100 a second: smoothed below half the rate, made g times louder and cut off at both ends"""
    v = (np.frombuffer(b, "u1").astype(float)-128)/128*g; pad = 24; v = np.r_[np.full(pad, -g), v, np.full(pad, -g)]; n = int(len(v)/R*FS); t = np.arange(n)/FS*R; k = np.arange(-12, 13); i = np.round(t).astype(int); y = np.zeros(n)
    for d in k: j = np.clip(i+d, 0, len(v)-1); u = t-j; y += v[j]*np.sinc(u)*np.cos(np.pi*np.clip(u/25, -.5, .5))**2
    a = int(pad/R*FS); return np.clip(y[a:n-a], -1, 1)
S4 = lambda w: bytes([len(w)+1, 0, 0, 0])+w.encode()+b"\0"
JOINT = S4("K2Node")+S4("Target")+S4("Target"); SENT = b"This node is disabled and will not be called. Drag off pins to build functionality."
SIDE = []
def solve(x, t0, n=13, e=90):
    """the bytes themselves: bounded least squares over n letters and e neighbours on either side; a sample at the lowest height counts only if the calculated wave lies above it. Every place of the clock is tried."""
    best = None; m = n+2*e
    for q in np.arange(-.5, .5, .05):
        a = t0+(q-e)/R; i = np.arange(int(np.ceil(a*FS)), int((a+(m-1)/R)*FS), 4); u = (i/FS-a)*R; H = .98*np.sinc(.98*(u[:, None]-np.arange(m))); y = x[i]*128+128; low = y < 4; st = 1/np.linalg.norm(H, 2)**2; c = z = np.full(m, 60.); t = 1.
        for _ in range(400): r = H@(z-128)+128-y; r[low] = np.maximum(r[low], 0); d = np.clip(z-st*(H.T@r), 0, 255); t2 = (1+(1+4*t*t)**.5)/2; z = d+(t-1)/t2*(d-c); c, t = d, t2
        r = H@(c-128)+128-y; r[low] = np.maximum(r[low], 0); k = (u > 20) & (u < m-20); r = np.sqrt((r[k]**2).mean()); best = min(best or (9e9,), (r, q, c), key=lambda v: v[0])
    w = list(b"LPaddle Speed"); g = best[2][e:e+n]; al = [np.sqrt(((best[2][j:j+n]-w)**2).mean()) for j in range(m-n) if abs(j-e) > 1]; print("   the thirteen bytes, misfit %.2f, start moved by %.2f: %s | text %s | mean distance %.1f, largest %.1f | at %d other places at least %.1f" % (best[0], best[1], np.round(g, 1).tolist(), w, abs(g-w).mean(), abs(g-w).max(), len(al), min(al)))
for name, f in FILES.items():
    v = np.frombuffer(ff(f, "-f", "rawvideo", "-pix_fmt", "gray"), "u1").reshape(-1, 50, 50).astype(float); d = np.abs(np.diff(v, axis=0)).mean((1, 2)); big = np.flatnonzero(d > 4)+1
    print(name, "frames", len(v), "| steps over 4 levels:", len(big), "by frame number modulo 4", np.bincount(big % 4, minlength=4), "| share of all change by modulo 4", np.round([d[np.arange(1, len(d)+1) % 4 == m].sum()/d.sum() for m in range(4)], 3))
    print("   the 152 steps at modulo 1: changed at all", int((d[0::4] > 0).sum()), "of", len(d[0::4]), "| last frame, brightest", int(v[-1].max()), "| first second with light over 76 above the lowest 6 rows: %.2f s; in the top row: %.2f s" % (np.flatnonzero((v[:, :44] > 76).any((1, 2)))[0]/30, np.flatnonzero((v[:, 0] > 76).any(1))[0]/30))
    X = np.frombuffer(ff(f, "-vn", "-ar", str(FS), "-f", "f32le"), "<f4").reshape(-1, 2).astype(float); x = X[:, 0]
    print("   sound %.3f s, average %.3f, swing of left minus right by second %s" % (len(x)/FS, x.mean(), np.round((X[:, 0]-X[:, 1])[:len(x)//FS*FS].reshape(-1, FS).std(1), 4).tolist()))
    for a, b in ((.85, 12.1), (12.2, 15.85), (15.95, 20.3)):
        p = np.diff(x[int(a*FS):int(b*FS)])**2; p = (p-p.mean())*np.blackman(len(p)); A = np.abs(np.fft.rfft(p, 1 << 22)); hz = np.arange(len(A))*FS/(1 << 22); o = []
        for c in (R, 2*R): w = abs(hz-c) < 2; m = abs(hz-c) < 150; i = np.argmax(np.where(w, A, 0)); o.append("%.3f at %.1f times" % (hz[i], A[i]/np.median(A[m])))
        e = np.arange(300, 4201, 100); lv = np.interp(hz, e, [np.median(A[abs(hz-q) < 100]) for q in e]); w = (hz > 300) & (hz < 4200); rel = np.where(w, A/lv, 0); i = rel.argmax(); print("   rate %5.2f to %5.2f s: %s | highest against its surroundings, 300 to 4,200: %.1f (%.1f times); without that division: %.1f" % (a, b, o, hz[i], rel[i], hz[np.argmax(np.where(w, A, 0))]))
    for nm, t, g in (("joint", JOINT, 1.), ("sentence", SENT, 2.85)):
        m = wave(t, g); r = slide(x, m); at = []; q = r.copy()
        while q.max() > .93 and len(at) < 40: i = int(q.argmax()); at.append((i/FS, round(float(q[i]), 3))); q[max(0, i-400):i+400] = 0
        b = np.frombuffer(t, "u1"); o = []
        for _ in range(300): o.append(slide(x, wave(bytes(rng.permutation(b)), g)).max())
        print("   %s: best %.3f; %d places over 0.93: %s | next %.3f | 300 other orders at most %.3f" % (nm, r.max(), len(at), sorted((round(a, 2), s) for a, s in at), q.max(), max(o)))
    # the name, by its own height at the ticks
    m = wave(b"\x0e\0\0\0LPaddle Speed\0"); r = slide(x[:int(12*FS)], m); i = int(r.argmax()); far = np.r_[r[:max(0, i-400)], r[i+400:]].max(); print("   'LPaddle Speed' with its length and end: best %.3f at %.2f s, next place %.3f" % (r[i], i/FS, far))
    for w in ("RPaddle Speed", "MPaddle Speed", "NPaddle Speed", "LPeddle Speed", "LPaddle Score", "LPlayer Speed", "LBottom Speed"): r2 = slide(x[:int(12*FS)], wave(b"\x0e\0\0\0"+w.encode()+b"\0")); print("      %s %.3f there" % (w, r2[max(0, i-6):i+7].max()), end="")
    print(); solve(x, i/FS+4/R)
    side = (X[:, 0]-X[:, 1])[int((16+(0 if name == "WebM" else .036))*FS):][:4*FS]; SIDE.append(side)
    for a, b in ((.85, 12.1), (15.95, 20.3)): p = x[int(a*FS):int(b*FS)]; print("   %.2f to %.2f s: within 5%% of the lowest height %.0f%% of the time" % (a, b, 100*(p < -.9).mean()))
L = max(((np.corrcoef(SIDE[0][3000:-3000], SIDE[1][3000+k:len(SIDE[1])-3000+k])[0, 1]), k) for k in range(-900, 901)); print("left minus right, 0:16 to 0:20, WebM against MP4: likeness at most %.3f, moved by %d samples" % L)
