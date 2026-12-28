"""letters.py SOUND.f32 RATE KINDS.npz KEY.npy EDGES.npz OUT.npz [SHIFT GAIN] : lays all copies of each character on each other and averages them. Every average is on the grid of the first copy, from 0.03 s before its edge to 0.03 s after its end."""
import sys, numpy as np
x = np.memmap(sys.argv[1], "<f4", "r"); fs = int(sys.argv[2]); lab = np.load(sys.argv[3])["lab"]; key = np.load(sys.argv[4], allow_pickle=True).item(); E = np.load(sys.argv[5]); sh = float(sys.argv[7]) if len(sys.argv) > 7 else 0.
ed = E["edge"][:len(lab)]*fs+sh; pad = int(.03*fs); N = int(1.0001390*fs)+2*pad; F = np.fft.rfftfreq(N); taper = np.ones(N); r = int(.004*fs); taper[:pad+r] = 0; taper[-pad-r:] = 0
out = {}; pos = np.full(len(lab), np.nan); M = 256
for g in range(lab.max()+1):
    q = [i for i in np.flatnonzero(lab == g) if int(round(ed[i]))-pad >= 0 and int(round(ed[i]))-pad+N <= len(x)]; s0 = [int(round(ed[i]))-pad for i in q]; ref = None; Y = [np.fft.rfft(np.array(x[s:s+N], float)*taper) for s in s0]
    if not q: out[g] = (np.zeros(N), 0, np.zeros(N)); continue
    ref = Y[0]
    for it in range(2):
        d = []
        for y in Y:
            C = y*ref.conj(); c = np.fft.irfft(C, N); c = np.r_[c[-M:], c[:M]]; k = int(c.argmax())-M; W = abs(C)*(F < 6000/fs); t = float(k)
            for _ in range(4): ph = np.angle(C*np.exp(2j*np.pi*F*t)); w = W*(abs(ph) < 1); t -= np.sum(w*F*ph)/np.sum(w*F*F)/2/np.pi
            d.append(t)
        d = np.array(d); ref = np.mean([y*np.exp(2j*np.pi*F*t) for y, t in zip(Y, d)], 0)
    Z = np.array([np.fft.irfft(np.fft.rfft(np.array(x[s:s+N], float))*np.exp(2j*np.pi*F*t), N) for s, t in zip(s0, d)], "f4"); a = Z.mean(0); mid = slice(pad+r, N-pad-r); g1 = Z[::2].mean(0); g2 = Z[1::2].mean(0) if len(Z) > 1 else g1
    one = np.sqrt(np.mean((Z[1:]-Z[:-1])[:, mid]**2)) if len(Z) > 1 else np.nan; pos[q] = np.array(s0)+pad+d
    out[g] = (a, len(q), Z.std(0)); print("%2d %r copies %4d; two single copies differ by %.4f, two half averages by %.4f; places on whole samples: scatter of the fraction %.3f; level %.3f" % (g, key.get(g), len(q), one, np.sqrt(np.mean((g1-g2)[mid]**2)), np.std((d-np.round(d-np.median((d+.5) % 1-.5)))), a[mid].std()), flush=True)
G = sorted(out); np.savez(sys.argv[6], avg=np.array([out[g][0] for g in G]), n=np.array([out[g][1] for g in G]), pad=pad, pos=pos, fs=fs)
