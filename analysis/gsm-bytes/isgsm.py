"""Step 1b and c: power left (below 15 kHz) by the best frame of each decoder, good frames 0 to 23 with 3 repeats or more.  PY -I -B isgsm.py WORK > isgsm.txt   (WORK/s1_SOUND_OPT.npz from read.py)"""
import sys, os, numpy as np
W = sys.argv[1]; L = {}; T = {"clip_f47ccf3f": "621998", "clip_5e1085c4": "781246", "unreal": "Unreal test", "jpeg": "JPEG test", "not_unreal": "not GSM"}; O = ["true decoder", "lag off", "no de-emphasis", "wrong pulse places"]
for s in T:
    for o in range(4):
        p = f"{W}/s1_{s}_{o}.npz"
        if os.path.exists(p): r = np.load(p); k = (r["reps"] >= 3) & (r["E"] >= 0); L[s, o] = r["left"][k]; print(f"{T[s]:12s} {O[o]:19s} blocks {k.sum():2d}  power left: median {np.median(r['left'][k]):.5f}, quarter below {np.percentile(r['left'][k], 25):.5f}, quarter above {np.percentile(r['left'][k], 75):.5f}")
c = np.percentile(L["not_unreal", 0], 5); print(f"5th percentile of the control: {c:.5f}")
for s in T:
    if (s, 0) in L: print(f"{T[s]}: {(L[s, 0] < c).mean():.0%} of blocks under it (mark 70%)", *[f"| {O[o]}: worse than the true decoder on {(L[s, o][:min(len(L[s, o]), len(L[s, 0]))] > L[s, 0][:min(len(L[s, o]), len(L[s, 0]))]).mean():.0%} of blocks" for o in (1, 2, 3) if (s, o) in L])
