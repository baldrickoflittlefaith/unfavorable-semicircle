"""recipe_heights.py CACHE_FOLDER   Click heights of FEND 5 and FEND 10 for every reading of the recipe (CHECKS.txt, changes 1 and 3)."""
import sys, numpy as np
sys.path.insert(0, "analysis/poem-page"); import read_poem as rp
Y = "archive-org/unfavorablesemicircle_201912/youtube2/"; S = 441; out = sys.argv[1]; r = {}
def lone(w, b):                                                           # G: where the tops of clicks that stand alone lie (CHECKS.txt, change 3)
    z = (w - b) * 96 / (128 - b); p = np.flatnonzero((z[1:-1] > z[:-2]) & (z[1:-1] >= z[2:]) & (z[1:-1] > 40) & (z[1:-1] < 110)) + 1
    k = [i for i in p if i > 5 * S and i < len(z) - 5 * S and max(np.abs(z[i - 5 * S:i - S]).max(), np.abs(z[i + S:i + 5 * S]).max()) < 20]
    a = np.angle(np.mean(np.exp(2j * np.pi * np.array(k) / S))) * S / 2 / np.pi; dev = (np.array(k) - a + S / 2) % S - S / 2; g = int(round(a + np.median(dev))) % S
    print(len(k), "lone clicks; spread of their tops", round(float(np.std(dev)), 1), "samples"); return g
for name, path in (("FEND 5", Y + "FEND 5-mfa-x2C30gs.webm"), ("FEND 10", Y + "FEND 10-hHguVHMWpGo.webm")):
    raw = rp.load_wave(path); low = rp.cut_at_silence(rp.remove_high_pitches(raw)); raw = raw[:len(low)]
    for f, w in (("F0", raw), ("F1", low)):
        b = np.median(w); g = lone(low, np.median(low)); print(name, f, "blank", b, "instant G", g)
        for h, d in (("G", g), ("Z", 0)):
            for late in (0, 3): r[f"{name}|{f}|{h}|{late}"] = w[d + late::S]
        for late in (0, 3):
            n = (len(w) - 2 * S) // S; at = np.arange(n) * S + g + late; best = w[at].copy()
            for k in range(-110, 111, 5): x = w[np.clip(at + k, 0, len(w) - 1)]; best = np.where(np.abs(x - b) > np.abs(best - b), x, best)
            r[f"{name}|{f}|M|{late}"] = best
np.savez(out + "/recipe.npz", **r)
