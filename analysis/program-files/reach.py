"""reach.py make CORPUS VOX.so BRILL.f32 OUT.npz | reach.py read RESULT.tsv : control 4. Twelve stretches a setting of the corpus, OURS, made into sound in the format and at the speed of each unknown sound, coded with a video sound coder, cut like the real pieces, to be found by seek.py at their own places."""
import sys, subprocess, ctypes, numpy as np
if sys.argv[1] == "read":
    import collections; G = collections.defaultdict(list)
    for l in open(sys.argv[2]):
        q = l.rstrip("\n").split("\t")
        if q[4] == "fwd": G[q[0], q[1], q[2]].append(q)
    T = {}
    for (s, f, v), a in G.items():
        q = max(a, key=lambda r: float(r[5])); ok = abs(int(q[8])-int(v)) <= 2; T.setdefault((s, f), []).append((ok, float(q[5]), ok and float(q[5]) >= .45 and int(q[7]) >= 10, float(q[6]) < .7*float(q[5])))
    for k, a in T.items(): print(f"{k[0]:28s} {k[1]:5s} at its own place {sum(x[0] for x in a):2d} of {len(a)}; at 0.45 or more with 10 parts {sum(x[2] for x in a):2d}, of these with a clear lead over the next place {sum(x[2] and x[3] for x in a):2d}; middle likeness there {np.median([x[1] for x in a if x[0]] or [0]):.3f}")
    sys.exit()
C, VS, BR, OUT_ = sys.argv[2:6]; sys.argv = ["x", C, "x", VS, "x"]; src = open(__file__.replace("reach.py", "seek.py")).read().split("def hp(")[0]; exec(src); OUT = OUT_; g = np.random.default_rng(7); N_ = 4096; P = []; M_ = []
def code(x, sr, c):
    a, fm = {"opus": (["-c:a", "libopus", "-b:a", "64k"], "webm"), "vorbis": (["-c:a", "libvorbis", "-b:a", "112k"], "webm"), "aac": (["-c:a", "aac", "-b:a", "94k"], "adts")}[c]
    e = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", *a, "-f", fm, "-"], input=np.clip(x, -1, 1).astype("<f4").tobytes(), capture_output=True, check=True).stdout; return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "-", "-ar", str(sr), "-ac", "1", "-f", "f32le", "-"], input=e, capture_output=True, check=True).stdout, "<f4").astype("f8")
def up(v, rate, sr):        # joined smoothly
    n = len(v); m = int(n*sr/rate); s = np.arange(m)*rate/sr; h = np.floor(s).astype(int); q = s-h; y = np.zeros(m)
    for k in range(-24, 25): y += np.sinc(q-k)*np.cos(np.pi*(q-k)/50)**2*v[np.clip(h+k, 0, n-1)]
    return y
def cub(y, s): h = np.floor(s).astype(int); q = s-h; return y[h]*(1-q)+y[h+1]*q
r = np.memmap(BR, "<f4", "r").reshape(-1, 2)[:, 1]
for snd, f, rate, sr, c, noise in (("OURS-BROAD", "u8", 4419.19, 48000, "opus", 0), ("OURS-BRILL-2400", "u8", 2400, 48000, "vorbis", 1.), ("OURS-BRILL-5000", "u8", 5000, 48000, "vorbis", 1.), ("OURS-BRILL-5000-faint", "u8", 5000, 48000, "vorbis", 3.), ("OURS-SLIM", "vox", 285, 48000, "opus", 0), ("OURS-HARVEST", "vox", 5000, 48000, "opus", 0), ("OURS-BELT", "s8", 12921.6, 48000, "opus", 0), ("OURS-S15", "u8", 44100, 44100, "aac", 0), ("OURS-S15", "s8", 44100, 44100, "aac", 0), ("OURS-S15", "alaw", 44100, 44100, "aac", 0), ("OURS-S15", "ulaw", 44100, 44100, "aac", 0), ("OURS-S15", "s16a", 44100, 44100, "aac", 0), ("OURS-S15", "vox", 44100, 44100, "aac", 0)):
    k = 0
    while k < 12:
        q = int(g.integers(len(S0)))
        if SZ[q] < 100000: continue
        p = int(g.integers(20000, SZ[q]-20000)); p -= (p+S0[q]) % 2; b = np.asarray(B[S0[q]+p-2000:S0[q]+p+(12000 if f.startswith("s16") else 6000)])
        if b.std() < 10: continue
        if f == "vox": o = np.empty(2*len(b), "f4"); a = np.ascontiguousarray(b); vx(a.ctypes.data, len(a), o.ctypes.data); v = o/128; lead = 4000
        elif f == "s16a": v = np.frombuffer(b.tobytes(), "<i2")/32768.; lead = 1000
        else: v = TAB[f][b]/128; lead = 2000
        x = up(v.astype("f8"), rate, sr) if rate != sr else v.astype("f8")
        if noise: z = int(g.integers(5*48000, 1100*48000)); w = np.asarray(r[z:z+len(x)], "f8"); x = .5*x/x.std()*w.std()/noise+w*.7
        y = code(x, sr, c); d = 0
        L = min(len(x), len(y)); F_ = lambda u: np.fft.rfft(u, 1 << 21); cc = np.fft.irfft(F_(y[:L])*np.conj(F_(x[:L])), 1 << 21); d = int(np.argmax(np.r_[cc[:3000], cc[-3000:]])); d = d if d < 3000 else d-6000
        if L < (lead+N_+20)*sr/rate+abs(d): continue
        for h in ((.25, -.25) if rate != sr else (0,)): P.append(cub(np.r_[y, 0, 0], np.clip((lead+h+np.arange(N_))*sr/rate+d, 0, L-1)).astype("f4")); M_.append(f"{snd}\t{f}\t{p+(int(I[q][6]) if len(I[q]) > 6 else 0)}\t{h}")
        k += 1
np.savez(OUT, P=np.stack(P), M=np.array(M_)); print(len(P), "pieces")
