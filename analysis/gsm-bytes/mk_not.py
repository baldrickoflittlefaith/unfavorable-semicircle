"""the control that is not GSM: every held block of a test sound becomes noise with the same spectrum (phases at random), clipped at full scale, repeated as often, coded the same way.  PY -I -B mk_not.py WORK NAME -> WORK/not_NAME.npz"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from mk import code, np
W, nm = sys.argv[1:3]; sys.argv = [sys.argv[0], W]; d = np.load(f"{W}/{nm}.npz"); s = d["s"]/32768; A = list(d["A"]) + [len(s)//160]; g = np.random.default_rng(5); x = np.zeros(len(s))
for a, c in zip(A, A[1:]):
    F = abs(np.fft.rfft(s[a*160:a*160+160])); b = np.fft.irfft(F*np.exp(2j*np.pi*g.random(81)), 160); b[:] = np.clip(b, -1, 1); x[a*160:c*160] = np.tile(b, c-a)
y, k, r = code(x); print("delay", k, "bitrate", r); np.savez(f"{W}/not_{nm}.npz", y=y, s=(x*32768).round().astype(np.int32), A=d["A"])
