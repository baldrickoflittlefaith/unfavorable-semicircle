"""The spoken characters with reading A taken off.   PY voice.py WORK > voice_noise.txt ; writes WORK/voice.wav for slots49999.py"""
from common import *; import restore_lib as rl; from scipy.io import wavfile
T = np.load(W + "tapeA.npy").astype(float); N = 34544; Rr = np.array(A[:, 1], float); tl = lambda m: T[(m + 1) * N:(m + 2) * N]
def take(k0, k1, f, sh=0):
    out = []; drop = []
    for k in range(k0, k1 + 1):
        x = rl.block(Rr, k, 0); a = tl(f(k) + sh); a = a - a.mean(); g = (x - x.mean()) @ a / (a @ a); y = x - x.mean() - g * a; out.append(y); drop.append((np.std(y) / np.std(x), g))
    return np.concatenate(out), np.array(drop)
c1, d1 = take(124, 143, lambda k: k); c0, d0 = take(124, 143, lambda k: k, 1); print("block, rest after A is taken off (share of the wave's height), gain; the same one block off:"); [print("  ", k, f"{a[0]:.2f} {a[1]:.2f} | {b[0]:.2f} {b[1]:.2f}") for k, a, b in zip(range(124, 144), d1, d0)]
av = np.mean([np.concatenate([rl.block(Rr, k + o, 0) - rl.block(Rr, k + o, 0).mean() for k in range(124, 144)]) for o in (0, 675, 1143)], 0); inA = np.concatenate([tl(k) for k in range(124, 144)])
np.save(W + "voice_clean.npy", c1.astype("f4")); fs = N / B; out = np.array(A[:int(1012 * R)], "f4"); out[:] = 0
def put(y, k0): t = (np.arange(int(len(y) / fs * R)) + .5) / R; i = int(round((P0 + k0 * B) * R)); v = np.interp(t * fs - .5, np.arange(len(y), dtype=float), y); out[i:i + len(v), 1] = v * .3 / np.std(v); out[i:i + len(v), 0] = out[i:i + len(v), 1]
put(c1, 124); put(av, 799); put(inA, 1267); wavfile.write(W + "voice.wav", R, np.clip(out, -1, 1).astype("f4"))
