"""version.py OUT(compare) PUB S.pkl : step 5"""
import sys, pickle, re, collections, numpy as np
new = pickle.load(open(sys.argv[1], "rb")); cls = pickle.load(open(sys.argv[1] + ".cls", "rb")); pub = pickle.load(open(sys.argv[2], "rb")); S = pickle.load(open(sys.argv[3], "rb")); err = lambda y, t: float(np.sqrt(np.mean((y - np.array(list(t)) - np.clip((y - np.array(list(t))).mean(), -2, 2)) ** 2)))
a = [(S[n]["y"][p:p + 24], S[n]["sg"]) for n, p in ((3, 624), (5, 843))]; z = sum(y / s ** 2 for y, s in a) / sum(s ** -2 for _, s in a); print("(a) the public class of 24 letters: error %s, limit 3.6" % [round(err(z, c), 1) for c in cls])
L = [(v, s, "new") for _, v, s in new] + [(p[0], bytes(p[1]), "held") for p in pub]
for w in (b"InputAction_Name", b"InputAction {InputActionName}", b"SetPinName", b"Set {PinName}"): print("(b)", w.decode(), "file versions", sorted(collections.Counter(v for v, s, _ in L if w in s).items()), sum(w in s for _, s, _ in L))
for c in (b"K2Node_InputAction\0", b"K2Node_VariableSet\0"): print("    indexes with", c[:-1].decode(), sorted(collections.Counter(v for v, s, _ in L if c in s).items()))
for v, s, k in L:
    i = s.find(b"85B233A843C15F3ACC54228E364AB796")
    if i >= 0: print("(c) list with 85B2, version", v, k, "actions named near it:", collections.Counter(re.findall(rb"InputAction ([A-Za-z]+)", s[max(0, i - 700):i + 100])).most_common(2), "| Set:", len(re.findall(rb"\0Set [A-Za-z]", s)))
y = S[25]["y"][2924:2928]; W = {m for _, s, _ in L for m in re.findall(rb"InputAction ([A-Za-z0-9]{4})\0", s)} | {b"Fire", b"Jump"}; print("(c)", sorted((round(err(y, t), 2), t.decode()) for t in W)[:4], "of", len(W), "| length byte", round(float(S[25]["y"][2920]) - 1, 1))
y = pickle.load(open(sys.argv[3] + ".y13", "rb")); sg = S[64]["sg"]; ins = lambda v, a, b: (v > a - sg) & (v < b + sg); print("(d) in digits %d, capitals %d, small letters %d, blank or other %d | length byte %.1f" % (ins(y, 48, 57).sum(), ins(y, 65, 90).sum(), ins(y, 97, 122).sum(), (~(ins(y, 48, 57) | ins(y, 65, 90) | ins(y, 97, 122))).sum(), S[64]["y"][123] - 1)); print("    blanks (32 +- 1.5 sigma):", int((abs(y - 32) < 1.5 * sg).sum()), "over 123:", int((y > 123 + sg).sum()))
