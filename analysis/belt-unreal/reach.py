"""reach.py HEADS WORK : our own test sounds. Genuine export tables (joints of Blueprints, versions 4.8 to 4.10) are cut to N rows, played as signed bytes (44,100 a second, slowed by S semitones), at the loudness of ⊕BELT 20, coded as AAC at 96 kbit, and read back by read.py without any help but the rough row length.
Printed: how often the size column is found, and the true error of the bytes. No names are read."""
from read import *
import sys, os, struct
rng = np.random.default_rng(11); H, WK = sys.argv[1:3]; os.makedirs(WK, exist_ok=True); src = []
for f in sorted(os.listdir(H)):
    if "." in f: continue
    b = open(H+"/"+f, "rb").read()
    if b[:4] != b"\xc1\x83\x2a\x9e" or not 437 <= struct.unpack_from("<i", b, 12)[0] <= 482: continue
    src.append(b)
rng.shuffle(src); tabs = []
for b in src:
    if len(tabs) == 8: break
    a = np.frombuffer(b[:len(b)//4*4], "<i4").astype("i8")
    for ph in range(1):
        ok = np.flatnonzero((a[7:-17]+a[6:-18] == a[24:]) & (a[6:-18] > 0) & (a[7:-17] > 1000)); 
        for c in range(17):
            r = ok[ok % 17 == c]; k = np.flatnonzero(np.diff(np.r_[-99, r]) != 17)
            for i, j in zip(k, np.r_[k[1:], len(r)]):
                if j-i > 260 and len(tabs) < 8: o = 4*(r[i]+6)-47+68*int(rng.integers(5, j-i-160)); t_ = np.frombuffer(b[o:o+68*150], "u1").astype(int); m_ = t_.reshape(-1, 68); good = len(t_) == 10200 and len(set((m_[:, 47]//4).tolist())) >= 20 and np.median(w8(m_[:, 23])) < -12 and (m_[:, 24] == 255).all(); tabs += [t_] if good else []; break
            else: continue
            break
print("tables", len(tabs))
for rows, semi in ((141, 21.25), (60, 19.75), (30, 11.25), (30, 7.25), (41, 54.27)):
    found = good = 0; e = []
    for i, t in enumerate(tabs):
        v = w8(t[:rows*68])/506.9; rate = 44100*2**(-semi/12); n = int((rows*68/rate+.4)*44100); y = at(np.r_[np.zeros(60), v, np.zeros(60)], np.arange(n)/44100*rate-.2*rate+60)
        f = f"{WK}/{i}_{rows}_{semi}"; y32 = np.c_[y, y].astype("<f4").tobytes(); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "2", "-i", "-", "-c:a", "aac", "-b:a", "96k", f+".m4a"], input=y32); x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f+".m4a", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2)[:, 0].astype(float)
        T = 68/rate; a = .2+rng.random()*T; m = rows-2
        try: r = read(x, 44100, a, m, T*(1+rng.normal(0, 3e-5)), None, verbose=0)
        except Exception as ex: print("   failed", type(ex).__name__); continue
        k = (r["s0"]-.2)/T; off = k-round(k); s = t.reshape(-1, 68)[int(round(k)):int(round(k))+m]; hit = abs(off) < .015 and round(k) >= 0; found += hit
        if hit and len(s) >= m-1: s = s[:m]; z = len(s); r = {k_: (v_[:z] if k_ in "OD" else v_) for k_, v_ in r.items()}; r["S"] = r["S"][:z-1]; r["P"] = r["P"][:z]; d = w8(r["O"][:, 0]-s[:, 47]); d2 = w8(r["D"][:, 39]-s[:, 39]); e.append((1.4826*np.median(abs(d)), (abs(d) <= 8).mean(), 1.4826*np.median(abs(d2)), np.mean(r["S"] == (s[:, 47]+256*s[:, 48])[:-1]), np.mean(abs(r["P"]-(s[:, 51]+256*s[:, 52]+65536*s[:, 53])) < 1500), np.median(abs(r["P"]-(s[:, 51]+256*s[:, 52]+65536*s[:, 53])))))
    e = np.array(e); print(f"rows {rows}, {semi} semitones down: column found {found} of {len(tabs)}", "" if not len(e) else "| middle error of the size's low byte %.1f, within 8: %.2f; error of the name number's low byte %.1f; whole size exactly right %.2f; position within 1500 bytes %.2f (middle miss %d)" % tuple(np.median(e, 0)), flush=True)
