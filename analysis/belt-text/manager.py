"""manager.py WORK : step 9b and 9c in the sounds. Fixed words of the index (public, from the engine's packages), laid on strings of the same length only."""
import sys, pickle, warnings, collections, numpy as np
def mis(h, w):
    c = np.array(list(w.encode()), float) if isinstance(w, str) else w; q = h-h.mean(); g = np.clip(q@c/(q@q+1e-9), 105, 145); b = np.clip(c.mean()-g*h.mean(), -6, 6); return float(np.sqrt(((g*h+b-c)**2).mean()))
warnings.simplefilter("ignore"); W = sys.argv[1]; rng = np.random.default_rng(8); ST = []; NM = "FindInBlueprintManager"
for n, s in enumerate(pickle.load(open(f"{W}/strands.pkl", "rb"))):
    M = s["M"]; m = np.nanmedian(M, 0); p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); o = m[p::2]; f = np.isfinite(o); b = (np.where(f, o, 0) > .2) & f; e = np.flatnonzero(np.diff(np.r_[False, b, False].astype(int)))
    for a, z in zip(e[::2], e[1::2]):
        if 4 <= z-a <= 45: ST.append((n, len(M), int(a), o[a:z]))
def orders(w, H, k=2000):
    "for k orders of the letters: strings under 6 steps, and the middle misfit"
    c = np.array(list(w.encode()), float); L = len(c); P = np.array([rng.permutation(c) for _ in range(k)]); P = P[(P != c).any(1)]; V = np.array(H); vm = V.mean(1); Q = V-vm[:, None]; vv = (Q*Q).sum(1); D = P-c.mean(); dd = (D*D).sum(1); F = Q@D.T; g = np.clip(F/(vv[:, None]+1e-9), 105, 145); r = c.mean()-g*vm[:, None]; r -= np.clip(r, -6, 6); e = np.sqrt(np.maximum((dd[None]-2*g*F+g*g*vv[:, None])/L+r*r, 0)); return (e < 6).sum(0), np.median(e, 0)
for w in [NM, "ClassName", "SchemaName", "ObjectClass", "NodeGuid", "PinCategory", "DefaultValue", "EdGraphSchema_K2", "SubCategory", "PinName", "Properties", "Description", "Functions", "Components", "IsReference", "IsSCSComponent", "ActorComponent", "Tooltip", "Comment", "EventData", "ReturnValue", "NodeTitle"]:
    H = [x for x in ST if len(x[3]) == len(w)]
    if not H: print(w, "no string of this length"); continue
    m = np.array([mis(x[3], w) for x in H]); s, md = orders(w, [x[3] for x in H]); r3 = np.array([x[1] >= 3 for x in H]); print(f"{w:24s} strings of {len(w)} letters {len(H):4d} | under 6 steps {(m < 6).sum():4d}, best order of the letters {s.max():3d} | middle misfit {np.median(m):5.1f}, orders best {md.min():5.1f} middle {np.median(md):5.1f} | 3 playings and more: {int((m[r3] < 6).sum())} of {int(r3.sum())}")
c = collections.Counter(); A = collections.defaultdict(list)
for x in ST: A[x[0]].append(x)
for n, v in A.items():
    P = None
    for x in v:
        L = len(x[3])
        if L in (12, 17, 18, 19, 26) and any(len(w) == L and mis(x[3], w) < 7 for w in ("K2Node_CallFunction", "K2Node_IfThenElse", "EdGraphNode_Comment", "K2Node_InputAction", "K2Node_VariableSet", "K2Node_VariableGet", "K2Node_ComponentBoundEvent")): P = x[2]+L
        if L == 16 and P is not None and mis(x[3], "EdGraphSchema_K2") < 7: c[x[2]-P] += 1; P = None
print("9c distances from a node's class to EdGraphSchema_K2:", c.most_common(8))
