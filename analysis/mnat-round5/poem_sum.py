"""poem_sum.py POEM.txt : is our text of the poem the one behind mnat's check sum? Marks: CHECKS.txt, step 10a"""
import sys, re, hashlib, itertools
T = "acd20703f65ed07663851b8000691db111c861c304a511112a7705d591d70612"; L = [l.rstrip("\n") for l in open(sys.argv[1], encoding="utf-8")]; L = [l for l in L if l.strip()]
n = 0; hit = []; opt = [(i, m.start()) for i, l in enumerate(L) for m in re.finditer(r"\[[^\]]*\]", l)]; punct = [(i, k) for i, k in opt if not L[i][k + 1].isalnum()]; base = [re.sub(r"[\[\]]", "", l) for l in L]; print("lines", len(L), "| open letters", len(opt) - len(punct), "| open signs", len(punct))
def drop(mask):
    out = []
    for i, l in enumerate(L):
        for (j, k), keep in sorted(zip(punct, mask), key=lambda x: -x[0][1]):
            if j == i and not keep: l = l[:k] + l[l.index("]", k) + 1:]
        out.append(re.sub(r"[\[\]]", "", l))
    return out
for mask in itertools.product((1, 0), repeat=len(punct)):
    for sep, end, strip in itertools.product(("\r\n", "\n"), (0, 1), (0, 1)):
        x = drop(mask); x = [l.strip() for l in x] if strip else x; s = sep.join(x) + (sep if end else ""); n += 1
        if hashlib.sha256(s.encode()).hexdigest() == T: hit.append((mask, repr(sep), end, strip))
for i, l in enumerate(base):      # one sign more, less or other anywhere
    for k in range(len(l) + 1):
        for v in [l[:k] + l[k + 1:]] + [l[:k] + c + l[k + e:] for c in map(chr, range(32, 127)) for e in (0, 1)]:
            n += 1
            if hashlib.sha256("\r\n".join(base[:i] + [v] + base[i + 1:]).encode()).hexdigest() == T: hit.append(("one sign", i + 1, k + 1, v[max(0, k - 5):k + 6]))
print("texts tried", n, "| equal to the check sum:", hit or "none")
