"""ours.py WORK OUT.tsv: test sounds made BY US (labelled ours) from two real files, read in ten ways at three clocks, band-limited or held, through Vorbis or AAC; then both stages are run on them. Counted, not used to move a mark.
The files are only read as data. 'no' sounds: the same bytes shuffled in the same readings, and noise."""
import sys, subprocess, pathlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).parent)); import texts as X, clock as C
from scipy.signal import resample
W = pathlib.Path(sys.argv[1]); X.setup(); S = X.Search(); G = np.random.default_rng(5); o = open(sys.argv[2], "w"); o.write(X.HEAD); rep = []
dll = open("/usr/lib/nvidia/wine/nvngx.dll", "rb").read()[:24000]; lic = open("/usr/share/licenses/spdx/MIT.txt", "rb").read() if pathlib.Path("/usr/share/licenses/spdx/MIT.txt").exists() else X.texts()["MIT"]*8
data = (dll[:9000]+lic+X.texts()["CRC-32 table"]+dll[9000:])[:24000]
def in16(b, law, top=0): a = np.empty(2*len(b)); a[1::2] = law(X.arr(b) ^ top); a[::2] = law(G.integers(0, 6, len(b))); return a
way = {"8 bit signed": lambda b: X.lin(X.arr(b)), "A-law": lambda b: X.alaw(X.arr(b)), "mu-law": lambda b: X.ulaw(X.arr(b)), "16 bit": lambda b: X.lin(X.arr(b)[1::2])+X.arr(b)[::2]/32768, "VOX": lambda b: X.adpcm(b, X.STEP, 2048, 1), "signed, 16 bit, A-law": lambda b: in16(b, X.alaw), "unsigned, 16 bit, A-law": lambda b: in16(b, X.alaw, 128), "unsigned, 16 bit, mu-law": lambda b: in16(b, X.ulaw, 128), "unsigned, 16 bit, 8 bit": lambda b: in16(b, X.lin, 128), "A-law backwards": lambda b: X.alaw(X.arr(b))[::-1]}
way["shuffled, 8 bit signed"] = lambda b: X.lin(G.permutation(X.arr(b))); way["shuffled, unsigned, 16 bit, A-law"] = lambda b: way["unsigned, 16 bit, A-law"](G.permutation(X.arr(b)).tobytes()); way["noise"] = lambda b: G.standard_normal(len(b))*.2
fs = 44100
for w, f in way.items():
    v = np.clip(f(data), -1, 1)
    for r in (360., 1500., 5000.):
        for how in ("smooth", "held"):
            n = int(len(v)*fs/r); n = min(n, fs*100); k = min(len(v), int(n*r/fs)); n = int(k*fs/r); t = np.arange(n)*r/fs
            x = resample(v[:k], n) if how == "smooth" else v[np.minimum(t.astype(int), k-1)]
            p = (W/"ours.wav").open("wb"); import wave; q = wave.open(p, "wb"); q.setnchannels(1); q.setsampwidth(2); q.setframerate(fs); q.writeframes((np.clip(x, -1, 1)*32000).astype("<i2").tobytes()); q.close(); p.close()
            c = "vorbis" if how == "smooth" else "aac"; g = W/("ours.webm" if c == "vorbis" else "ours.m4a"); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(W/"ours.wav"), "-c:a", "libvorbis" if c == "vorbis" else "aac", "-b:a", "96k", str(g)], check=True)
            a = C.cut(g, 1, fs, 0, n); h = a.shape[1]//2//1024*1024; two = []
            for u in (a[0, :h], a[0, h:2*h]):
                y, _ = C.waves(u, fs); k0 = C.swing(C.place(y, r, fs)[:, 0]); k1 = max(C.swing(C.place(y, r*e, fs)[:, 0]) for e in (.9863, 1.0137)); R = C.lines(y, 4, fs); b = int(round(r*len(u)/fs)); two.append((float(R[max(b-2, 0):b+3].max()) >= 25, k0 >= .03 and k0 >= 4*k1))
            line = all(z[0] for z in two); pl = all(z[1] for z in two); name = f"ours: {w}, {r:.0f}, {how}"; ta = {}; m = o.tell(); sr = 8000 if r < 2600 else fs; z = C.cut(g, 1, sr, 0, int(n*sr/fs))[0].astype("f8")
            for d in range(4): S.values(X.at(z, r, sr, d, 4), f"{name}\tone\t{r}\t{d}/4\t0", o, ta)
            o.flush(); H = {}
            for l in open(sys.argv[2]):
                l = l.rstrip("\n").split("\t")
                if l[0] == name and l[-1] == "HIT": H.setdefault(l[7], (l[8], l[5], l[6], l[11]))
            print(name, "| line", line, "place", pl, "| values", k, "| texts hit", len(H), H, "| best", ta["best"][:3], flush=True)
