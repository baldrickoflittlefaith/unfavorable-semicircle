"""Second addition to test 2 (exploratory): the best local agreement of two rows of the main sample's notes.   python -B phrase.py > phrase.txt"""
import numpy as np, torch; from compare import row, order, D, G; DP = range(-12, 13)
def mat(r): X = torch.zeros((97, len(r)), device=G); [X.__setitem__((q + 48, k), 1.) for k, s in enumerate(r) for q in s]; return X
def score(a, b, perms):                          # perms: P x len(b), len(b) = empty beat -> best sums, places
    A, B = mat(a), torch.nn.functional.pad(mat(b), (0, 1)); M = torch.stack([torch.roll(B, d, 0).T @ A for d in DP]); na, nb = A.sum(0), B.sum(0); S = 3 * M - na[None, None] - nb[None, :, None]; P = torch.tensor(perms, device=G); h = torch.zeros((len(P), len(DP), len(a) + 1), device=G); top = torch.zeros(len(P), device=G); at = [None] * len(P); start = torch.zeros_like(h, dtype=torch.long)
    for k in range(len(b)):
        s = S[:, P[:, k]].permute(1, 0, 2); n = h[:, :, :-1] + s; z = start[:, :, :-1]; z = torch.where(h[:, :, :-1] <= 0, torch.full_like(z, k), z); h = torch.nn.functional.pad(n.clamp(min=0), (1, 0)); start = torch.nn.functional.pad(z, (1, 0)); v, i = h.flatten(1).max(1)
        if len(P) == 1 and v[0] > top[0]: d, e = divmod(int(i[0]), len(a) + 1); at[0] = (list(DP)[d], e - 1, k, int(start[0, d, e]))
        top = torch.maximum(top, v)
    return top.cpu().numpy(), at[0]
if __name__ == "__main__":
    R = {p: row(p) for p in (1, 2, 3)}; M = {p: [{q for i, q in s if i == 0} for s in R[p][0]] for p in R}
    for a, b in ((2, 3), (2, 1), (3, 1)):
        v, (d, ea, eb, s) = score(M[a], M[b], np.arange(len(M[b]))[None]); fa, fb = R[a][1], R[b][1]; sh = ea - eb; print("part %d with part %d: best sum %d, pitch %+d, beats %d to %d of part %d = %d to %d of part %d" % (a, b, v[0], d, s + fb, eb + fb, b, s + sh + fa, ea + fa, a))
        for nm, per in (("all beats mixed", None), ("mixed inside the 17 beats", 17)): r = np.concatenate([score(M[a], M[b], np.array([order(len(M[b]), per) for _ in range(100)]))[0] for _ in range(100)]); print("   %s: middle %d, 99%% %d, highest %d, share as good %.4f" % (nm, np.median(r), np.quantile(r, .99), r.max(), (r >= v[0]).mean()))
        print("   beat of part %d: part %d | part %d  " % (b, a, b), " ".join("%d:%s|%s" % (k + fb, "/".join(map(str, sorted(M[a][k + sh]))) or ".", "/".join(map(str, sorted(q + d for q in M[b][k]))) or ".") for k in range(s, eb + 1)), flush=True)
