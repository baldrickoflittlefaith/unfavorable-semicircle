"""Step 4e: which kinds of source give MOTH's wave at any loudness? Run: python -B step4e.py SPEECHLIST MUSICLIST PROGRAMFILE TEXTFILE"""
from step4 import *
R = np.load(f"{W}/meas_c.npy"); o, e = summary(R[ODD]), summary(R[~ODD]); n = sys.argv[5]; s = source(n, sys.argv[1:5]); y = fwd(loud(s[:, 0].astype(np.float32)), FB, WET); del s
def cut_(T, db): z = np.concatenate([y[int((t - 2) * SR):int((t - 2) * SR) + NL] for t in T]); z = codec(np.stack([np.clip(z * 10 ** (db / 20), -1, 1)] * 2, 1), "vorbis")[:, 0]; return np.array([measure(z[i * NL:(i + 1) * NL], t) for i, t in enumerate(T)])
r = min(((cost(summary(cut_(T[ODD], db)), o), db) for db in range(-20, 41, 5))); m = summary(cut_(T[~ODD], r[1])); d = m - e
marks = [abs(d[0]) <= .03, abs(np.log(m[1] / e[1])) <= .15, np.nanmedian(np.abs(d[2:43])) <= 2, (np.abs(d[43:]) <= 2).sum() >= 4]
print(f"{n}: best loudness {r[1]} dB (cost {r[0]:.2f}); even: {tell(m, e)}; marks met (between, crossings, thirds, lines): {['yes' if q else 'no' for q in marks]} -> {'fits' if all(marks) else 'excluded' if marks.count(False) >= 2 else 'open'}", flush=True)
