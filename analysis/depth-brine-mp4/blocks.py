"""Step 5, AAC blocks: is right/left one constant per block and scale-factor band, and where does the residue lie? PYTHON -B blocks.py > blocks.txt"""
from lib import *
HI = 23                                                                                          # bands under 2,540 Hz; the hiss stops at 2,500
def tiles(A, B):
    s = lambda Z: np.add.reduceat(Z.astype("f8"), SFB[:HI], 1)[:, :HI]; A, B = A[:, :SFB[HI]], B[:, :SFB[HI]]; k = s(A*B)/(s(A*A)+1e-30); w = np.repeat(np.arange(HI), np.diff(SFB[:HI+1])); return k, s((B-k[:, w]*A)**2)/(s(B*B)+1e-30), s((B-G3*A)**2)
def test(nm, x, st):
    """x two sides, st stretches (s) of plain hiss"""
    best = []; X = x[:, int(st[0][0]*R):int(st[0][0]*R)+60*N+2*N]
    def run(ph):
        O = [[], [], []]
        for a, b in st:
            i = int(a*R)//N*N+ph; n = int((b-a)*R)//N
            for o, v in zip(O, tiles(*[mdct(x[c, i:i+N*n]) for c in (0, 1)])): o.append(v)
        return [np.concatenate(o) for o in O]
    def nums(k, r, e): c = r < 1e-5; l = 4*np.log2(np.abs(k)+1e-12); m3 = c & (np.abs(l+3) < .02); ot = c & ~m3; wh = ot & (np.abs(l-np.round(l)) < .02); return c.mean(), m3.mean(), ot.mean(), wh.sum()/max(ot.sum(), 1), 1-m3.mean(), e[~m3].sum()/e.sum(), int(ot.sum()), wh.sum(), (~c).mean(), {int(q): int(((np.round(l) == q) & wh).sum()) for q in np.unique(np.round(l[wh]))}, int(((np.abs(k) < 1e-9)).sum())
    ph = range(0, 1024, 1); sc = []
    a = int(st[0][0]*R)//N*N
    for p in ph: k, r, e = tiles(*[mdct(x[c, a+p:a+p+N*400]) for c in (0, 1)]); l = 4*np.log2(np.abs(k)+1e-12); c = (r < 1e-5) & (np.abs(l+3) > .02) & (np.abs(l-np.round(l)) < .02); sc.append(int(c.sum()))
    o = np.argsort(sc)[::-1]; p0 = int(o[0]); print(f"{nm}: constants of another whole step (not -3), in 400 blocks, by phase: best phase {p0} ({sc[p0]}), next phases more than 2 off {max(v for i, v in enumerate(sc) if min(abs(i-p0), 1024-abs(i-p0)) > 2)}, middle {np.median(sc):.0f}")
    for d in (0, 300):
        q = nums(*run((p0+d) % 1024)); print(f"   {'at that phase' if not d else '300 samples off'}: right/left one constant in {q[0]:.1%} of block-bands; exactly 2^(-3/4) in {q[1]:.1%}; another constant {q[2]:.3%} ({q[6]}), of them a whole step of 2^(1/4) {q[3]:.0%} {q[9]}; right coded on its own {q[8]:.2%} | block-bands that are not 2^(-3/4): {q[4]:.2%} of the area, {q[5]:.1%} of the residue's energy")
    return p0
H9 = {0: [(40, 100), (140, 175)], 8: [(10, 95), (110, 170)], 1: [(5, 175)], 5: [(5, 175)], 12: [(5, 175)], 15: [(5, 175)]}
if __name__ == "__main__":
    for n, st in H9.items(): x = load(M4/f"♐BRINE {n}.mp4"); test(f"BRINE {n}, MP4 (its own clock)", x, st)
    test("BRINE 0, Tomas F's WAV (its own clock)", load(WAVF), H9[0]); test("BRINE 0, WebM (Vorbis)", webm(0), H9[0]); y = load(WAVF); 
    d = y[1]-G3*y[0]; print("WAV: share of 1,024-sample blocks of plain hiss that agree with 2^(-3/4) to 1e-4:", f"{np.mean([np.abs(d[i:i+N]).max() < 1e-4 for i in range(40*R, 100*R, N)]):.0%}")
