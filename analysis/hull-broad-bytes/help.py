"""help.py DIR LIST : the long help texts of genuine Blueprints, in pieces of 32 letters, laid on HULL. Run: PYTHON -B help.py DIR LIST"""
import sys, re; from solver import *
D = sys.argv[1]; x = np.load(D+"/hull.npy"); R = 1829.725; per = 3; V = {}
for f in open(sys.argv[2]).read().split():
    b = open(f, "rb").read()
    for m in re.finditer(rb"(?=(..\0\0)([\t\r\n -~]{33,1500})\0)", b, re.S):
        if int.from_bytes(m.group(1), "little") == len(m.group(2))+1: V[m.group(2)] = 1
P = {}
for s in V:
    for i in range(0, len(s)-31, 8): P.setdefault(s[i:i+32], []).append((s, i))
K_ = list(P); B = np.array([np.frombuffer(p, "u1") for p in K_], "f4"); print("long strings %d, different pieces of 32: %d" % (len(V), len(K_)))
pos = torch.arange(1.5, 30.5, 1/per, device=dev); K = kern(pos[:, None]-torch.arange(32, device=dev, dtype=torch.float32)[None], .955, 60)
for nm, T in (("AS THEY ARE", B), ("REVERSED", B[:, ::-1].copy()), ("ONE LETTER ON", np.where(B > 64, B+1, B))):
    for a, b, g in ((.8, 12.1, 1.), (12.13, 15.9, 1.8), (15.9, 20.33, 2.85)):
        M = torch.clamp((torch.tensor(T, device=dev)@K.T-128)*g+128, 0, 255); hits = []; low = 1e9
        for q in range(8):
            F = cuts(x, [a+q/8/R], R, int((b-a)*R)-2, per)[0].clamp(0, 255).unfold(0, M.shape[1], per); f2 = (F**2).sum(1); sd = F.std(1)
            for j in range(0, len(M), 4096):
                m = M[j:j+4096]; e = ((f2[None]-2*m@F.T+(m**2).sum(1)[:, None])/M.shape[1]).clamp(min=0).sqrt(); e = torch.where(sd[None] > 8, e, 99*torch.ones_like(e)); low = min(low, e.min().item()); w = torch.nonzero(e < 12)
                hits += [(int(k)+j, int(i)+q/8, e[k, i].item()) for k, i in w.tolist()[:20000]]
        ch = {}
        for k, i, e in hits:
            for s, o in P[K_[k]]: ch.setdefault((s, round(i-o)), {}); ch[s, round(i-o)][o] = min(ch[s, round(i-o)].get(o, 99), e)
        good = sorted(((len(v), s, i, np.mean(list(v.values()))) for (s, i), v in ch.items() if len(v) >= 4), reverse=True, key=lambda t: (t[0], -t[3])); print("%-14s %.1f to %.1f s: lowest misfit %.1f, pieces under 12: %d, chains of four and more: %d" % (nm, a, b, low, len(hits), len(good)))
        seen = []
        for n, s, i, e in good:
            if any(abs(i-j) < 30 for j in seen): continue
            seen.append(i)
            if len(seen) < 14: print("     at %.2f s: %d pieces in a row, mean misfit %.1f, text of %d letters: %s" % (a+i/R, n, e, len(s), repr(s[:90].decode())))
