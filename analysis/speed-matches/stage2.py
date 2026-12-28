"""Stage 2: do eight separate pieces of A fall on one straight line in B? See CHECKS.txt.
PYTHON -I stage2.py PAIRS.tsv OUT i n     PAIRS: kind, key A, side, middle of the lead in A (s), key B, side, middle in B (s), speed"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage1 import *; from stage1 import _hw, _hi, _lo
NOT1 = len(sys.argv) > 5
FP, SP = 8, np.exp(np.arange(-104, 105)*.02)


def power1(x, fps):
    """power() of stage1 with one look for every row instead of three: enough at 8 rows a second, and three times as fast."""
    m = int((len(x)-NFFT)/(FS/fps))+1 if len(x) >= NFFT else 0; i = (np.arange(m)*FS/fps).astype(int); out = []
    for a in range(0, m, 1024): X = np.abs(sf.rfft(x[i[a:a+1024, None]+np.arange(NFFT)]*_hw, axis=1))**2; c = np.concatenate([np.zeros((len(X), 1)), X.cumsum(1)], 1); out.append((c[:, _hi]-c[:, _lo])/(_hi-_lo))
    return np.concatenate(out) if out else np.zeros((0, NB))


def chan(x, sd): return x.mean(1) if sd == "" else x[:, 1 if sd == "R" else 0]
def region(it, mid, most=1200):
    if it[2] <= most: return 0., read(it)
    a = min(max(0, mid-most/2), it[2]-most); return a, read(it, a, most)
def slow(a, r, fps=FP): n = sf.next_fast_len(len(a), True); return feat(power1(resample(np.r_[a, np.zeros(n-len(a), a.dtype)], int(n/44100*r*FS)).astype(np.float32)[:int(len(a)/44100*r*FS)], fps), fps)


def lay(pcs, H_, SP=SP, both=True):
    """Own best place of every piece (seconds from the start of A's stretch, sound). A place is ranked by score x root of its length, or short, sped-up pieces win by luck."""
    best = [(-9,)]*len(pcs)
    for r in SP[abs(SP-1) > .04] if NOT1 else SP:
        hay = {}
        for i, (o, p) in enumerate(pcs):
            q = slow(p, r)
            if len(q) < 16 or len(q) >= len(H_)-4: continue
            n = len(q)//16*16; q = q[:n]
            if n not in hay: hay[n] = Hay(H_, n)
            for back_ in (0, 1) if both else (0,):
                s, j, sh = hay[n].best(q[::-1] if back_ else q); best[i] = max(best[i], (s*np.sqrt(n), s, back_, float(r), sh, j/FP))
    return best


def line(best, off, PL):
    """Largest set of pieces that agree. Backwards, later pieces come earlier."""
    top = []
    for i, a in enumerate(best):
        if len(a) < 6: continue
        v = [k for k, b in enumerate(best) if len(b) == 6 and b[2] == a[2] and abs(b[3]/a[3]-1) <= .02 and abs(b[4]-a[4]) <= .5 and abs(b[5]-a[5]-(off[k]-off[i])*a[3]*(-1 if a[2] else 1)) <= .5*max(1, a[3])+.02*abs(off[k]-off[i])*a[3]]
        top = max(top, v, key=len)
    return top


def steady(p, A, o):
    """Why a piece is left out, or nothing."""
    x = p[:len(p)//4410*4410].reshape(-1, 4410)
    if (x.std(1) > 1e-3).mean() < .5: return "silent"
    E = power1(resample(p, int(len(p)/4)).astype(np.float32), FP)
    if np.median(np.log10(E+1e-12).std(0))*10 < 1: return "steady"
    q = feat(E, FP); h = Hay(A, len(q)); return "repeats" if len(A) > len(q)+3*FP and h.best(q, (max(0, int((o-1)*FP)), int((o+1)*FP)+1))[0] > .5 else ""


if __name__ == "__main__":
    I = {x[0]: x for x in items()}; jobs = [l.rstrip("\n").split("\t") for l in open(sys.argv[1])][int(sys.argv[3])::int(sys.argv[4])]; out = open(sys.argv[2]+sys.argv[3], "a"); have = {l.split("\t")[0] for l in open(sys.argv[2]+sys.argv[3])}
    for jb in jobs:
        kind, ka, sa, ma, kb, sb, mb, r0 = jb; tag = " ".join(jb)
        if tag in have: continue
        A, B, ma, mb, r0 = I[ka], I[kb], float(ma), float(mb), float(r0); tb, xb = region(B, mb, min(1200, max(600, 160*r0))); FB = feat(power1(chan(xb, sb), FP), FP); ta, xa = region(A, ma); FA = feat(power1(chan(xa, sa), FP), FP)
        res = {}
        for scale, span in (("wide", min(120, A[2])), ("near", min(60/r0, A[2]))):
            if scale == "near" and span > 100: continue
            PL = span/8; s0 = min(max(0, ma-span/2), A[2]-span); w = chan(read(A, s0, span, 44100), sa); pcs = [(i*PL, w[int(i*PL*44100):int((i+1)*PL*44100)]) for i in range(8)]
            why = [steady(p, FA, s0+o-ta) for o, p in pcs]; use = [x for x, y in zip(pcs, why) if not y]
            if len(use) < 3: res[scale] = dict(left=why, agree=0); continue
            b = lay(use, FB); v = line(b, [o for o, _ in use], PL); d = dict(start=round(s0, 2), piece=PL, left=why, agree=len(v), of=len(use), best=[[round(float(z), 3) for z in x[1:]] for x in b], at=[o for o, _ in use], on=v, tb=tb)
            wh = lay([(0, w)], FB, r0*np.exp(np.arange(-8, 9)*.01))[0]; d["whole"] = [round(float(z), 3) for z in wh[1:]] if len(wh) == 6 else None; res[scale] = d
        out.write(tag+"\t"+A[1]+"\t"+B[1]+"\t"+json.dumps(res)+"\n"); out.flush(); print(tag, A[1], B[1], {k: (v["agree"], v.get("of"), v.get("whole")) for k, v in res.items()}, flush=True)
