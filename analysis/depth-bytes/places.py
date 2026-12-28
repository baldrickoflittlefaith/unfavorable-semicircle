"""places.py: G of CHECKS.txt.  nice PYTHON -B places.py > places.txt"""
from ruler import *
E = P/"analysis"; CH = {"A": load(E/"depth-order2/56-64-38-60-50-joined.mp3", ch=1)[0], "B": load(E/"depth-elsewhere/clips/18-82-30-97-13-68-joined.mp3", ch=1)[0]}
def alone(x, s=None):
    """right less what the left predicts, one gain, fitted on hiss far from the recording"""
    g = np.median([(x[0][i:i+R]@x[1][i:i+R])/(x[0][i:i+R]@x[0][i:i+R]) for i in range(5*R, len(x[0])-R, 5*R)]); return x[1]-g*x[0], 1/g
PL = [("BRINE 3", 3, 130.0, 134.7, "A"), ("BRINE 0 WAV, 1st", "w", 33.2, 36.0, "A"), ("BRINE 0 WAV, 2nd", "w", 104.6, 107.4, "A"), ("BRINE 0 WAV, 3rd", "w", 134.0, 137.9, "A"), ("BRINE 2", 2, 104.0, 110.8, "B"), ("BRINE 7", 7, 83.2, 90.1, "B"), ("BRINE 8", 8, 98.0, 106.2, None), ("BRINE 9", 9, 173.9, 178.4, None)]
sd = {}; last = {}; print("place | on, off (s) | seconds | place in the file: byte of its video | fit on the ruler, first half, second half | from .. to on the ruler | step from the place before, ms")
for n, v, u, w, c in PL:
    if v not in sd: x = a if v == "w" else load(video(v)); sd[v] = alone(x)
    y, g = sd[v]; q = bp(y[int((u-1)*R):int((w+1)*R)], 20, 1000)[R:-R]; m = np.abs(q); big = np.sort(sf.next_fast_len(1) and np.array([m[i:i+R//50].max() for i in range(0, len(m)-R//50, R//50)]))[-10:].min(); on = np.flatnonzero(m > .1*big); quiet = m[:R//4].max()/big
    e = on; i0, i1 = e[0], e[-1]; t0, t1 = u+i0/R, u+i1/R; s = f"{n:17s} | {t0:8.4f} {t1:8.4f} | {t1-t0:.3f} | {t0*5000:7.0f} to {t1*5000:7.0f} | hiss left {g:.4f} times right, rest before {quiet:.3f} of peak"
    if c:
        z = q[i0:i1]; h = len(z)//2; k0 = int(.05*R); o, l = place(z[k0:-k0], CH[c], 40, 1200); o -= k0; o1, l1 = place(z[k0:h], CH[c], 40, 1200); o2, l2 = place(z[h:-k0], CH[c], 40, 1200); s += f" | fit {l:.3f}, halves {l1:.3f} {l2:.3f} apart {(o2-h-(o1-k0))/R*1000:+.2f} ms | {o/R:.4f} to {(o+len(z))/R:.4f}"
        if c in last: s += f" | {(o/R-last[c][0])*1000:+.1f} ms (time between the places in the video{'s' if last[c][1] != v else ''}: {t0-last[c][2] if last[c][1] == v else 180-last[c][2]+t0:.1f} s)"
        last[c] = ((o+len(z))/R, v, t1)
    print(s)
print("== the hiss under the recording, BRINE 0's WAV. The recording is taken out of the left side with one gain")
def ph(h, r=5000.):
    k = np.arange(len(h))/R; X = np.fft.irfft(np.pad(np.fft.rfft(h), (0, len(h)//2)), 2*len(h)//2*2) if 0 else None; U = sf.irfft(np.pad(sf.rfft(h), (0, len(h)+1-(len(h)//2+1))), 2*len(h)); U = np.clip(U/U.std(), -4, 4)**4; U = U-U.mean(); T = np.arange(len(U))/(2*R); return U, T
def step(h, t0): U, T = ph(h); z = (U*np.exp(-2j*np.pi*5000*(T+t0))).sum(); return np.angle(z)/2/np.pi, abs(z)/np.sqrt((U**2).sum())
for (p, q) in ON:
    s = slice(int(p*R), int(q*R)); D_ = d[s]; al = (bp(a[0][s], 40, 700)@bp(D_, 40, 700))/(bp(D_, 40, 700)@bp(D_, 40, 700)); L = a[0]-al*d; be = al/G+1; w = int((q-p)*R); r = lambda i: np.sqrt((L[i:i+w]**2).mean())
    i = int(p*R); rows = [("before", i-w-R//10), ("under it", i), ("after", i+w+R//10)]
    print(f"{p:.2f} s: recording in left {al:+.3f}, in right {be:+.3f} (of what the subtraction shows), left/right {al/be:.3f} |", " | ".join(f"{k}: level {20*np.log10(r(j)/r(rows[0][1])):+.2f} dB, clock at {step(L[j:j+w], j/R)[0]:+.3f} of a step (strength {step(L[j:j+w], j/R)[1]:.1f})" for k, j in rows))
print("== how loud the recording is in BRINE 0 against DEPTH's copy, same moments, soft ends: gain, dB, per band", B)
for k, S in ((38, ON[0]), (60, ON[2]), (50, ON[2])):
    c = cut(k); w = d[int(S[0]*R):int(S[1]*R)]; m = int(.8*R); s, z, i = max((lambda pl: (pl[1], z, int(round(pl[0]))))(place(w[z:z+m], c)) for z in range(0, len(w)-m, int(.1*R))); h = np.hanning(m); x, y = w[z:z+m]*h, c[i:i+m]*h; o = [20*np.log10(np.linalg.norm(bp(x, *b))/np.linalg.norm(bp(y, *b))) for b in B]; print(k, np.round(np.array(o)-o[1], 1), "0 = 150 to 400 Hz")
