"""kind.py CLASSES.pkl NPZ:FROM:TO : which kind of object, in which version, has sizes like these? The low bytes against all common classes of the engine in the held packages."""
import sys, pickle, numpy as np
C = pickle.load(open(sys.argv[1], "rb")); f, a, b = sys.argv[2].split(":"); q = np.load(f)["O"][int(a):int(b), 0]; d = (np.arange(256)+128) % 256-128; K = np.exp(-d**2/2/2.5**2); K /= K.sum()
def table(l): h = sum(np.bincount(x[:, 4] & 255, minlength=256)/len(x)**.5 for x in l); return .9*np.real(np.fft.ifft(np.fft.fft(h/h.sum())*np.fft.fft(K)))+.1/256
T = {k: table(l) for k, l in C.items() if len(l) >= 5 and sum(map(len, l)) >= 40}; gain = lambda q: sorted(((float(np.log(p[np.round(q).astype(int) % 256]*256).sum()), *k) for k, p in T.items()), reverse=True)
print("rows", len(q), "| kinds x versions", len(T), "| gain over even chance:"); [print("   %7.1f  %s, file version %d" % r) for r in gain(q)[:8]]
print("   control, the same readings moved by 32, 64 ... 224 of 256, best of all kinds:", [round(gain(q+s)[0][0], 1) for s in range(32, 256, 32)])
