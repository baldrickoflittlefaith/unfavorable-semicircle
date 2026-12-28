"""held.py : part 3 (iii) of CHECKS.txt. Each inner pause and the pause before L, both sides, against all of one-offs/ (LOCK included), forwards and backwards, speed 1, either sign."""
from common import *; import json
R = 2000; P = json.load(open(W+"place.json")); Q = [(p, q) for c, p, q in P["pauses"] if q-p > 40000]; sys_b = {"left": (250, 900), "right": (20, 320)}
L = dec(LOCK, 2, r=R); fl = {k: bp(L[:, s], *b, R) for s, (k, b) in enumerate(sys_b.items())}
PC = [(k, i, fl[k][p*R//SR+20:q*R//SR-20]) for k in sys_b for i, (p, q) in enumerate(Q)]
files = sorted(f for f in glob.glob("one-offs/**/*.*", recursive=True) if f.rsplit(".", 1)[1] in ("webm", "mkv", "mp4", "m4a")); print(len(files), "files,", len(PC), "pieces")
rng = np.random.default_rng(2); H = {}
def best(pc, y, lo=None, hi=None, B=1 << 19):
    "strongest likeness of either sign, in blocks to save memory; lo to hi is left out"
    b = (0., 0); n = len(pc)
    for a in range(0, len(y)-n+1, B):
        c = np.abs(ncc(pc, y[a:a+B+n-1]))
        if lo is not None: c[max(0, lo-a):max(0, hi-a)] = 0
        m = int(c.argmax()); b = max(b, (float(c[m]), a+m))
    return b
found = []; NP = 0
for f in files:
    try: X = dec(f, 2, r=R)
    except Exception: print("no sound:", f); continue
    if len(X) < 4000: continue
    chans = [X[:, 0]] if abs(X[:, 0]-X[:, 1]).max() < 1e-3 else [X[:, 0], X[:, 1]]
    for ci, v in enumerate(chans):
        for k, b in sys_b.items():
            y = bp(v, *b, R)
            if rms(y) < 1e-5: continue
            for kk, i, pc in PC:
                if kk != k: continue
                for rev in (0, 1):
                    m, j = best(pc[::-1] if rev else pc, y, *((int(24*R), int(36*R)) if "LOCK-P5" in f else ())); H.setdefault((k, i, rev), []).append((m, os.path.basename(f)[:28], ci, round(j/R, 2)))
            if len(y) > 60*R and NP < 60 and ci == 0:   # control: a piece of the file itself, with noise of its own strength/2 added, must be found
                a = int(rng.integers(5*R, len(y)-5*R)); pc = y[a:a+2000]; pc = pc+.5*rms(pc)*(lambda z: z/rms(z))(bp(rng.normal(0, 1, 2400), *b, R)[200:2200]); m, j = best(pc, y); found.append((abs(j-a) < 4, round(m, 2))); NP += 1
print("control pieces found at their place:", sum(a for a, _ in found), "of", len(found), "lowest likeness", min(b for _, b in found))
for k in sorted(H): h = sorted(H[k], reverse=True)[:3]; print(k[0], "pause", k[1]+1, "backwards" if k[2] else "forwards ", [(round(float(a), 2), b, "LR"[c], d) for a, b, c, d in h])
