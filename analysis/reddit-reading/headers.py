"""T8: frames, speed and length of every first-channel file, from the MP4 headers. nice PYTHON -B analysis/reddit-reading/headers.py > analysis/reddit-reading/headers.txt"""
import os, re, struct, collections, numpy as np
def boxes(b, i, j):
    while i + 8 <= j:
        n, t = struct.unpack(">I4s", b[i:i + 8]); h = 8
        if n == 1: n = struct.unpack(">Q", b[i + 8:i + 16])[0]; h = 16
        if n == 0: n = j - i
        if n < h: return
        yield t, i + h, min(i + n, j); i += n
def info(p):
    s = os.path.getsize(p)
    with open(p, "rb") as f:
        o = 0; m = None
        while o + 8 <= s:
            f.seek(o); h = f.read(16); n, t = struct.unpack(">I4s", h[:8])
            if n == 1: n = struct.unpack(">Q", h[8:16])[0]
            if n < 8: break
            if t == b"moov": f.seek(o); m = f.read(n); break
            o += n
    if not m: return None
    r = {}
    for t, a, b in boxes(m, 8, len(m)):
        if t == b"mvhd": v = m[a]; q = struct.unpack(">IQ", m[a + 20:a + 32]) if v else struct.unpack(">II", m[a + 12:a + 20]); r["long"] = q[1] / q[0]
        if t != b"trak": continue
        k = {}
        for t2, a2, b2 in boxes(m, a, b):
            if t2 != b"mdia": continue
            for t3, a3, b3 in boxes(m, a2, b2):
                if t3 == b"mdhd": v = m[a3]; k["d"] = struct.unpack(">IQ", m[a3 + 20:a3 + 32]) if v else struct.unpack(">II", m[a3 + 12:a3 + 20])
                if t3 == b"hdlr": k["h"] = m[a3 + 8:a3 + 12]
                if t3 == b"minf":
                    for t4, a4, b4 in boxes(m, a3, b3):
                        if t4 == b"stbl":
                            for t5, a5, b5 in boxes(m, a4, b4):
                                if t5 == b"stsz": k["n"] = struct.unpack(">I", m[a5 + 8:a5 + 12])[0]
        if k.get("h") == b"vide": r["frames"] = k["n"]; r["pic"] = k["d"][1] / k["d"][0]
        if k.get("h") == b"soun": r["snd"] = k["d"][1] / k["d"][0]
    return r
D = "archive-org/first-channel-clips/"
for s in ("brill", "original"):
    R = {}; bad = 0
    for f in os.listdir(D + s):
        if not f.endswith(".mp4"): continue
        try: r = info(D + s + "/" + f)
        except Exception: r = None
        if not r or "frames" not in r or not r["pic"]: bad += 1; continue
        R[f] = (r["frames"], round(r["frames"] / r["pic"], 2), r["pic"], r.get("snd", 0), r["long"])
    print("\n" + s, len(R), "files read,", bad, "not"); fr = collections.Counter((a, round(b)) for a, b, *_ in R.values()); print("  frames, frames a second: files", fr.most_common(14))
    odd = [(f, a) for f, a in R.items() if fr[(a[0], round(a[1]))] <= 3]; print("  combinations with three files or fewer:", len(odd))
    for f, a in odd[:12]: print("    ", f, a[0], "frames,", a[1], "a second, picture %.2f s, sound %.2f s" % (a[2], a[3]))
    if s == "brill":
        N = {int(m[1]): a for f, a in R.items() if (m := re.search(r"BRILL (\d+)-", f))}
        for a in range(0, 30000, 3000):
            q = [N[n] for n in N if a <= n < a + 3000]
            if q: L = np.array([z[4] for z in q]); print(f"  {a} to {a + 2999}: {len(q)} files, length middle {np.median(L):.3f}, 1% {np.percentile(L, 1):.3f}, 99% {np.percentile(L, 99):.3f}, longer than 5.0: {(L > 5.0).mean():.2f}, 5.5 or more: {(L >= 5.5).mean():.3f}")
    print("  files at 15 a second:", sorted(f for f, a in R.items() if round(a[1]) == 15)); print("  picture lengths:", collections.Counter(round(a[2], 2) for a in R.values()).most_common(5), "sound lengths:", collections.Counter(round(a[3], 2) for a in R.values()).most_common(6))
