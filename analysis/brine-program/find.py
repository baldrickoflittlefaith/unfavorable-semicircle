"""find.py DIR VIDEO FOLDER FROM-TO ...: step 4b the other way round, for many files: pieces of 400 values of the sound against every text file under FOLDER (line ends CR LF and LF). Marks as in CHECKS.txt (0.7, and 1.5 times the best place in other pieces of text)."""
import sys, pathlib, re, numpy as np, scipy.fft as sf
D, n, F = sys.argv[1:4]; W = 400; u = np.load(f"{D}/BRINE_{n}_f.npy").astype(float)[:900000]
def hp(x): c = np.cumsum(np.r_[0, np.pad(x, 50, mode="reflect")]); return x-(c[101:]-c[:-101])/101
u = np.clip(hp(u), -120, 120); P = [a for r in sys.argv[4:] for a in range(int(r.split("-")[0]), int(r.split("-")[1])-W+1, W)]
fs = sorted(p for p in pathlib.Path(F).rglob("*") if p.is_file() and p.suffix in (".js", ".css", ".html", ".htm", ".txt", ".json", ".xml", ".idl", ".in", ".svg", ".h", ".cpp", ".cc", ".frag", ".vert", ".glsl")); best = {a: [] for a in P}
def run(buf, names, how):
    x = hp(np.frombuffer(b"".join(buf), "u1").astype(float)); N = sf.next_fast_len(len(x)+W, real=True); X = sf.rfft(x, N); c2 = np.cumsum(np.r_[0, x*x]); sd = np.sqrt(np.maximum(c2[W:]-c2[:-W], W*25)); st = np.cumsum([0]+[len(b) for b in buf])
    for a in P:
        q = u[a:a+W]-u[a:a+W].mean(); c = sf.irfft(X*np.conj(sf.rfft(q, N)), N)[:len(sd)]/sd/np.sqrt((q*q).sum())
        for k in np.argpartition(c, -3)[-3:]: i = int(np.searchsorted(st, k, "right"))-1; best[a].append((round(float(c[k]), 3), names[i]+how, int(k-st[i])))
for how in (" CRLF", " LF"):
    buf, names, t = [], [], 0
    for p in fs:
        b = p.read_bytes().replace(b"\r\n", b"\n"); b = b.replace(b"\n", b"\r\n") if how == " CRLF" else b
        buf.append(b); names.append(str(p.relative_to(F))); t += len(b)
        if t > 4e6: run(buf, names, how); buf, names, t = [], [], 0
    if t > W: run(buf, names, how)
print(len(fs), "files")
for a in P: r = sorted(best[a], reverse=True); print(a, "FOUND" if r[0][0] >= .7 else "     ", r[0], r[1][:2])
