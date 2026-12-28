"""Step 2b: as step 2, but the colour of the noise before the phaser is found as well. Run: python -B step2b.py"""
from step2 import *
def shaped(n, S, rng):                                                    # noise with level S (dB) at the pitches E3*2^(1/6)
    X = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); f[0] = f[1]; X *= 10 ** (np.interp(np.log(f), np.log(E3 * 2 ** (1 / 6)), S) / 20) * (f > 10) * (f < 19500); return np.fft.irfft(X, n)
def play(S, db, fb, wet, T, seed): rng = np.random.default_rng(seed); return [np.clip(10 ** (db / 20) * fwd(shaped(6 * SR, S, rng), fb, wet, t0=t - 4)[2 * SR:], -1, 1) for t in T]
def find(R, fb, wet, T, rounds=14):
    tgt = np.nanmean(R, 0); S = -np.log2(E3 / 400).clip(0) * 6.; db = 0.
    for i in range(rounds):
        m = np.nanmean([measure(y, t) for y, t in zip(play(S, db, fb, wet, T, i), T)], 0); S = S + np.clip(.8 * (tgt[2:29] - m[2:29]), -6, 6); S = np.maximum(np.nan_to_num(S), S.max() - 90); k = S[:9].mean(); S -= k; db += k * 0 + np.clip((tgt[0] - m[0]) * 30, -6, 6)
    return S, db
if __name__ == "__main__":
    R = np.load(f"{W}/moth_meas.npy"); o, e = summary(R, ODD), summary(R, ~ODD); res = []; To, Te = T[ODD], T[~ODD]
    for fb in (.5, .8, .9, .95, .98):
        for wet in (1., .8, .5, .3):
            S, db = find(R[ODD], fb, wet, To); M = np.array([measure(y, t) for y, t in zip(play(S, db, fb, wet, To, 99), To)]); m = summary(M, M[:, 0] > -1); res.append((cost(m, o), fb, wet, db, S)); print(f"feedback {fb} wet {wet} loudness {db:.1f}: cost {res[-1][0]:.2f} | odd, model/MOTH: {tell(m, o)}", flush=True)
    res.sort(key=lambda r: r[0])
    for c, fb, wet, db, S in res[:3]: M = np.array([measure(y, t) for y, t in zip(play(S, db, fb, wet, Te, 7), Te)]); m = summary(M, M[:, 0] > -1); print(f"JUDGED feedback {fb} wet {wet}: even, model/MOTH: {tell(m, e)}\n   source, dB per 1/3 octave from 40 Hz: {np.round(S - S[:9].mean(), 1)}")
    np.savez(f"{W}/source.npz", S=res[0][4], db=res[0][3], fb=res[0][1], wet=res[0][2])
