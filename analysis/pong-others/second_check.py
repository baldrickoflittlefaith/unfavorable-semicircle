"""second_check.py HULL_BYTES NOISE.pkl : HULL's boxes in 150399 again, without lib.py: no blur model, one single correlation over all 20,700 bytes at every distance; other number formats, backwards and the four other sounds as controls."""
import sys, pickle
import numpy as np
def alaw(b):
    i = b ^ 0x55; e = (i >> 4) & 7; m = (i & 15) << 4; v = np.where(e == 0, m+8, (m+264) << np.maximum(e-1, 0)); return np.where(i & 128, v, -v)/32768.
F = {"A-law": alaw, "8-bit": lambda b: (b-128)/128., "signed": lambda b: ((b+128) % 256-128)/128.}
h = np.clip(np.round(np.load(sys.argv[1])[:22079]), 0, 255).astype(int); idx, box = h[:1230], h[1320:]
D = pickle.load(open(sys.argv[2], "rb"))
def slide(s, t):
    n = 1 << 21; t = t-t.mean(); c = np.fft.irfft(np.fft.rfft(s, n)*np.fft.rfft(t, n).conj(), n)[:len(s)-len(t)+1]; a = np.r_[0, np.cumsum(s)]; q = np.r_[0, np.cumsum(s*s)]; L = len(t); return c/np.sqrt(np.maximum((q[L:]-q[:-L])-(a[L:]-a[:-L])**2/L, 1e-9)*(t@t))
for nm, k in (("150399", "fa8ce465"), ("809259", "8f9439bb"), ("176309", "d66ea459")):
    a = [v for m, v in D.items() if m.startswith(k)][0]["a"].astype(float)[1600:]; s = a.reshape(-1) if nm == "809259" else a[:, 0]
    for f, g in F.items():
        for w, t in (("boxes", box), ("boxes backwards", box[::-1]), ("index", idx)):
            r = slide(s, g(t)); i = int(r.argmax()); far = np.r_[r[:max(0, i-200)], r[i+200:]].max(); print("%s %-6s %-15s best %.3f at %d, next %.3f" % (nm, f, w, r[i], i, far))
