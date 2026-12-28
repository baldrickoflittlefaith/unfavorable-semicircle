"""small.py HULL... no paths needed: python small.py BRINE_MP4_FOLDER. Three small checks, each with its mark set before the run.
1. BROAD's "just intonation" tones: mnat gives 46 tones as whole multiples of 12.2755 Hz and a chime at 1,105 Hz. Bytes played at 4,419.19041 a second that repeat every k bytes give tones at multiples of 4,419.19041/k.
   If 12.2755 is 4,419.19041 divided by a whole number to within 0.0001 Hz, and 1,105 by 4, the tones are repeats in the bytes and need no music.
2. Do BRINE's MP4 copies begin and end with silence, and how long (mnat: about 50 bytes, 10 ms, are unheard at each join)?
3. The noise of 832347 (61460): likeness of the sound with itself 384 values later and next to it, and 32 later (mnat 0.464 and 0.410 against 0.13 to 0.15)."""
from common import *
import pickle
c = 4419.19041; print("1.", [(k, round(c / k, 4)) for k in (358, 359, 360, 361, 4)], "360 = 2 x 2 x 2 x 3 x 3 x 5: rows of 3, 4, 5, 6, 8, 9, 10, 12 ... bytes all give multiples of the same tone")
w = pickle.load(open(ROOT + "/analysis/season15/inputs/noise.pkl", "rb"))
for i in range(16):
    x = sound(f"{sys.argv[1]}/♐BRINE {i}.mp4").astype(float).mean(1); e = np.sqrt(np.convolve(x * x, np.ones(48) / 48, "same")); m = np.median(e); k = np.nonzero(e > m / 4)[0]; print(f"2. BRINE {i}: {len(x)} samples; sound from {k[0]} to {k[-1]}; last loud value {len(x) - k[-1]} before the end") if i < 3 or i in (5, 11, 12) else 0
for h, v in w.items():
    if "61460" in str(v["ids"]) or "832347" in str(v["label"]) + str(v["ids"]):
        a = v["a"].astype(float); a = a[3600:58700]
        for ch in range(a.shape[1]): z = a[:, ch]; print("3. side", ch, {L: round(corr(z[:-L], z[L:]), 3) for L in (31, 32, 33, 64, 383, 384, 385, 576, 768, 1152)})
        f = a[:len(a) // 384 * 384].reshape(-1, 12, 32, a.shape[1]).mean(1); p, q = f[:len(f) // 2].mean(0), f[len(f) // 2:].mean(0); print("   average of 32 values, first half against second:", round(corr(p.ravel(), q.ravel()), 3)); break
