"""The pictures: name -> brightness, shown, dotted"""
import sys, numpy as np
sys.path[:0] = ["analysis/turned", "analysis/undither", "analysis/copied-parts"]
from lib import raw
def load():
    import pictures, panels
    P = pictures.pictures(); out = {}
    J = panels.extra()["JALVINSACH, rows moved back"]; a = J["raw"].astype(np.float32).copy(); a[J["y"] < 0] = np.nan; P["JALVINSACH, rows moved back"] = a
    s = P["SECOND"]; h, w = s.shape[0] // 4 * 4, s.shape[1] // 4 * 4; import warnings; warnings.simplefilter("ignore"); P["SECOND"] = np.nanmean(s[:h, :w].reshape(h // 4, 4, w // 4, 4, 3), (1, 3))
    F = np.concatenate([np.fromfile(f"viewer/composites/series/fend-{i}.rgb", np.uint8).reshape(-1, 3)[:50000] for i in (0, 1)])[58808:58808 + 9801 * 3:3].astype(np.float32); P["FEND chart 3"] = np.repeat(F[:, 2].reshape(99, 99, 1), 3, 2)
    first = ["BROTHER"] + [k for k in P if k.startswith("GOLDEN") and "whole" not in k] + ["LOYAL", "RAPID", "CLEAN", "BROAD", "LOCK", "BRILL", "BRING"] + [k for k in P if k.startswith("HARVEST")] + ["FEND chart 3", "FOND bands", "FOND lines", "DELOCK still", "CFO", "JALVINSACH, rows moved back", "SECOND"] + [f"Season {s}, one layout" for s in ("4", "5", "7b", "16", "17")] + ["NODE", "PORT", "RUN"]
    for k in first: out[k] = raw(P[k])
    return out
if __name__ == "__main__":
    for k, (f, ok, d) in load().items(): print(k, f.shape, "shown %.2f" % ok.mean(), "dotted" if d else "shades", "lit %.2f" % (f[ok] > 30).mean())
