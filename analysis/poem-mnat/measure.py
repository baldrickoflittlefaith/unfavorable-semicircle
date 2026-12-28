"""measure.py CACHE_FOLDER   Takes the heights out of the five videos, one at a time, and keeps them in CACHE_FOLDER (outside the project).
Run from the project folder. Uses the functions of poem-page/read_poem.py unchanged; needs about 8 GB of free memory."""
import sys, os, glob, numpy as np
sys.path.insert(0, "analysis/poem-page"); import read_poem as rp
Y = "archive-org/unfavorablesemicircle_201912/youtube2/"; S = 441; out = sys.argv[1]
V = {"FEND 5": Y + "FEND 5-mfa-x2C30gs.webm", "FEND 10": Y + "FEND 10-hHguVHMWpGo.webm", "FEND 12": Y + "FEND 12-aHdHjDQxbOo.webm", "FOND 0": Y + "FOND 0-3a9LSIXuKNc.webm",
     "MAX TEND": glob.glob("one-offs/second-channel/*MAX_TEND*.webm")[0]}
def grid(w):                                                              # G: the instant with the largest variance; last 20,000 characters
    n = len(w) // S * S; t = w[max(0, n - 20000 * S):n]; return max(range(0, S, 3), key=lambda d: t[d::S].var())
def highest(w, d):                                                        # M: the point furthest from the blank within a quarter of a character
    n = (len(w) - 2 * S) // S; b = np.median(w[d::S]); at = np.arange(n) * S + d; best = w[at].copy()
    for k in range(-110, 111, 5): x = w[np.clip(at + k, 0, len(w) - 1)]; best = np.where(np.abs(x - b) > np.abs(best - b), x, best)
    return best
first = None
for name, path in V.items():
    if os.path.exists(f"{out}/{name}.npz"): first = first if first is not None else np.load(f"{out}/{name}.npz")["ours"]; continue
    raw = rp.load_wave(path); w = rp.cut_at_silence(rp.remove_high_pitches(raw)) if name != "FEND 10" else rp.cut_at_silence(rp.remove_high_pitches(raw)); raw = raw[:len(w)]
    r = {}; d = grid(w); d0 = grid(raw)
    r["F1G"] = w[d::S]; r["F1M"] = highest(w, d); r["F1G3"] = w[d + 3::S]; r["F1M3"] = r["F1M"]
    r["F0G"] = raw[d0::S]; r["F0M"] = highest(raw, d0); r["F0G3"] = raw[d0 + 3::S]; r["F0M3"] = r["F0M"]
    e = rp.find_best_delay(w); h = rp.read_heights(w, e); r["whole"] = h; start = 0
    if first is not None and name != "FEND 10": h, start = rp.line_up(h, first)
    smear = rp.learn_smear(h, rp.remove_smear(h)[0]) if name != "FEND 10" else rp.IDEAL_SMEAR
    m = rp.remove_smear(h, smear)[0]
    r.update(ours=h, marks=m, smear=smear, start=start, delays=[d, d0, e])
    if first is None: first = h
    np.savez(f"{out}/{name}.npz", **r); print(name, "seconds", len(w) / 44100, "instants (variance filtered, unfiltered, ours)", d, d0, e, "start", start, "marks", (m != 0).sum(), "blank level", np.median(w), flush=True)
