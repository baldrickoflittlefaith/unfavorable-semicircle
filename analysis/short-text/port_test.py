"""port_test.py : are the two readings of PORT found again in the other playings of its repeated passage?"""
from core import *
F = next(l.rstrip("\n").split("\t")[6] for l in open("analysis/short-text/inputs.tsv") if "PORT" in l.split("\t")[5]); about = (0, 715.354, 1372.26, 2087.61, 3148., 3863.)
for t, R, side, off, text in ((992.753, 21.135, "R", 76.27, "ANSILINSANWHELSOANTHESOIDSTH"), (1261.5241, 106.334, "D", 74.35, "HIGHAGEINFTOOPHIFILAVESETINDDINGOFT")):
    pick = lambda x: x[1] if side == "R" else x[0]-x[1]; a = t-4; ref = pick(audio(F, a, BL, ch=2))[:BL*SR]; base = max(p for p in about if p <= t); print("reading at %.2f s, %s" % (t, text))
    for p in about:
        s = a-base+p; w = 6; x = pick(audio(F, max(0, s-w), BL+2*w, ch=2)); n = len(x)+len(ref); c = np.fft.irfft(np.fft.rfft(x, n)*np.conj(np.fft.rfft(ref, n)), n)[:max(1, len(x)-len(ref)+1)]; d = int(np.argmax(c)); y = x[d:d+len(ref)]
        if len(y) < len(ref): print("   playing from %.0f s: cut short" % p); continue
        like = float(np.corrcoef(y, ref)[0, 1]); X = torch.fft.rfft(torch.tensor(y[None].astype("f4"), device=dev)); m = len(text); w_ = 32
        C = torch.tensor([[0, 4+(m-w_)/2/R, R, w_, 1, 1, off, 1, 0]], device=dev, dtype=torch.float32); h = refine(X, len(y), C, .35)[0]; best = max(sum(1 for i, q in enumerate(h["text"]) if 0 <= i+k < m and text[i+k] == q) for k in range(-m, m))/m
        print("   playing from %.0f s: likeness of the sound %.3f, rate %.2f, C %.2f, L %.0f, characters alike %.0f %%: %s" % (p, like, h["R"], h["C"], h["L"], 100*best, h["text"]), flush=True)
