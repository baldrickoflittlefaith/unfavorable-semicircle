"""search.py LIST OUT SIDES [nodecoy] [all4] : part 2 and 3 of CHECKS.txt. Every file of LIST (lines "length|path") against the pauses, all speeds, both directions, with shuffled pauses as control. One line of JSON a file in OUT; files already there are passed over.
SIDES e.g. right,pulse,left:2 (only the first two hours). nodecoy: no control pieces. earlier: a known case, LOCK's own sound 14 s before the pauses. nobreak: LOCK with 25.9 to 34.3 s silenced. all4: left pieces from all four pauses. LIST may also be 'programs:HEARTHSTONE.exe,DOOM3.exe' or 'raw:FILE.f32:rate'."""
from engine import *; import sys, time
LST, OUT, SIDES = sys.argv[1], sys.argv[2], [z.split(":")[0] for z in sys.argv[3].split(",")]; CAP = {z.split(":")[0]: float((z+":1e9").split(":")[1]) for z in sys.argv[3].split(",")}; HRS = max(CAP.values()); ALL4 = "all4" in sys.argv; ND = "nodecoy" in sys.argv
X = dec(LOCK, 2, 0, 62)
if "earlier" in sys.argv: X = np.roll(X, 14*SR, 0)   # known case: LOCK's own sound 14 s before each pause
rng = np.random.default_rng(11); Xd = X.copy()
for p, q in PAUSES:
    for c in (0, 1): F = np.fft.rfft(X[p-400:q+400, c]); Xd[p-400:q+400, c] = np.fft.irfft(np.abs(F)*np.exp(2j*np.pi*rng.random(len(F))), q-p+800)
PC = {}; WN = {}
for sd in SIDES:
    S = SIDE[sd]; w = None if sd != "left" or ALL4 else [1, 3]; PC[sd] = pieces(X[:, S["c"]], S, sd, which=w, decoy=1 if sd == "pulse" and not ND else 0)
    if sd != "pulse" and not ND: PC[sd] += pieces(Xd[:, S["c"]], S, sd, which=w, decoy=0)
    if sd != "pulse": WN[sd] = (windows(X[:, S["c"]], S, sd), windows(Xd[:, S["c"]], S, sd))
TMP = W+f"copy_{os.getpid()}.s16"
def chunks(f, C=900, ov=60):
    "stereo float32 pieces of a file, 16,000 a second, one after the other"
    p = subprocess.Popen(["nice", "ffmpeg", "-nostdin", "-v", "error", "-threads", "2", "-i", f]+(["-t", str(HRS*3600)] if HRS < 1e8 else [])+["-map", "0:a:0", "-ac", "2", "-ar", str(RS), "-f", "f32le", "-"], stdout=subprocess.PIPE); left = np.zeros((0, 2), "f4"); b = 0; keep = open(TMP, "wb")
    while True:
        d = p.stdout.read(((C+ov)*RS-len(left))*8); a = np.frombuffer(d[:len(d)//8*8], "f4").reshape(-1, 2); x = np.vstack([left, a]); (np.clip(a, -1.99, 1.99)*16384).round().astype("<i2").tofile(keep); keep.flush()
        if len(a) == 0 and b: break
        if "nobreak" in sys.argv and b == 0: x = x.copy(); x[int(25.9*RS):int(34.3*RS)] = 0   # LOCK itself, without the break that is searched for
        yield b*C, x
        if len(x) < (C+ov)*RS: break
        left = x[C*RS:].copy(); b += 1
    p.stdout.close(); p.wait(); keep.close()
def segment(kind, f, c, a, b):
    if kind == "file":
        i = int(a*RS); x = np.fromfile(TMP, "<i2", (int(b*RS)-i)*2, offset=i*4).reshape(-1, 2)[:, c]/16384.
        if "nobreak" in sys.argv: t = a+np.arange(len(x))/RS; x[(t > 25.9) & (t < 34.3)] = 0
        return x
    x, r = f; return x[int(a*r):int(b*r)].astype(float)
def run(name, kind, f, it, r0):
    t0 = time.time(); H = {}; T = {}; n = 0; ns = 1
    for base, x in it:
        n += len(x)-(0 if n == 0 else 60*r0); mono = x.shape[1] == 1 or rms(x[:, 0]-x[:, 1]) < .03*rms(x[:, 0])+1e-7; ns = max(ns, 1 if mono else 2)
        for c in range(1 if mono else 2):
            g = x[:, c]
            if np.abs(g).max() < 1e-6: continue
            for sd in SIDES:
                if base >= CAP[sd]*3600: continue
                h, t = sieve(g, r0, SIDE[sd], PC[sd], base=base); np_ = len(PC[sd]); half = np_ if ND else np_//2
                for v, tt, s, z in h: H.setdefault((sd, int(z % np_ >= half)), []).append((v, tt, s, z % np_, c, int(z >= np_)))
                for z, v in t.items():
                    k = (sd, int(z % np_ >= half), int(z >= np_))
                    if v[0] > T.get(k, (0,))[0]: T[k] = tuple(np.round(v, 4).tolist())+(c,)
                for k in H:
                    if len(H[k]) > 4000: H[k] = sorted(H[k], reverse=True)[:2000]
            del g
    R = dict(name=name, seconds=round(n/r0), sides=ns, sieve={"%s %s %s" % (k[0], "decoy" if k[1] else "true", "backwards" if k[2] else "forwards"): v for k, v in T.items()}, second={})
    for sd in SIDES:
        if sd == "pulse": continue
        for dcy in (0,) if ND else (0, 1):
            o = []
            for v, tt, s, z, c, r_ in ranked(H.get((sd, dcy), []), len(PC[sd]), SIDE[sd], sd):
                reach = 1. if sd == "right" else 9.; a = max(0, tt-reach*s); q = segment(kind, f, c, a, tt+(reach+1)*s)
                if len(q) < 200: continue
                y = refine(q, RS if kind == "file" else r0, SIDE[sd], WN[sd][dcy], tt, s, r_, base=a)
                if y: o.append((round(y[0], 3), round(y[1], 4), r_, c, {str(k): (round(u[0], 3), round(u[1], 3), int(u[2])) for k, u in y[2].items()}))
            R["second"][f"{sd} {'decoy' if dcy else 'true'}"] = sorted(o, key=lambda z: -z[0])[:6]
    R["took"] = round(time.time()-t0, 1); open(OUT, "a").write(json.dumps(R, ensure_ascii=False)+"\n"); print(name[-50:], R["seconds"], "s, sides", ns, {k: v[0][:3] if v else None for k, v in R["second"].items()}, R["took"], flush=True)
done = {json.loads(l)["name"] for l in open(OUT)} if os.path.exists(OUT) else set()
if LST.startswith("programs:"):
    for f, step in zip(LST[9:].split(","), (32., 32.698)):
        # bytes held for their length: eight samples a byte
        x = np.repeat(np.frombuffer(open(f, "rb").read(), "u1").astype("f4")/128-1, 8); r = 48000/step*8; run(os.path.basename(f), "raw", (x, r), ((b/r, x[b:b+int(960*r)][:, None]) for b in range(0, len(x), int(900*r))), r)
elif LST.startswith("raw:"):
    _, f, r = LST.split(":"); x = np.memmap(f, "f4", "r"); r = int(r); run(os.path.basename(f), "raw", (x, r), ((b/r, np.array(x[b:b+960*r])[:, None]) for b in range(0, len(x), 900*r)), r)
else:
    for l in open(LST):
        d, f = l.rstrip("\n").split("|", 1)
        if f in done: continue
        try: run(f, "file", f, chunks(f), RS)
        except Exception as e: print("FAILED", f, repr(e)[:200], flush=True)
if os.path.exists(TMP): os.remove(TMP)
