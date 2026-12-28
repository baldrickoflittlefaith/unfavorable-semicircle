"""belt_family.py PUB.pkl STRANDS.pkl : who else has the numbers of the boxes; how firm are the six readings. CHECKS.txt, step 3e"""
import sys, pickle, re, io, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    sys.argv = [sys.argv[0], sys.argv[2], sys.argv[1]]; from belt_file import q, st, strand, G
    from belt_order import strings, mis, allg, AG
g = [x.encode() for x in G]; J = [i for i, p in enumerate(q) if b"\x05\0\0\0Jump\0" in p[1]]; print("public indexes with a Jump:", len(J), "| with any of the five numbers:", [i for i in J if any(x in q[i][1] for x in g)], "| outside those with a Jump:", [i for i, p in enumerate(q) if i not in J and any(x in p[1] for x in g)])
gun = [i for i, p in enumerate(q) if b"Gun offset from the camera location" in p[1]]; mi = [i for i, p in enumerate(q) if b"Mouse input\0" in p[1] and b"Movement input\0" in p[1]]; print("with the tooltip 'Gun offset from the camera location':", gun, "| with the two comments 'Mouse input' and 'Movement input':", mi)
S = [(n, a, h) for n, s in enumerate(st) for a, h in strings(strand(s)) if len(h) == 32]; e0 = [np.sort(mis(h, AG))[:2] for _, _, h in S]; rng = np.random.default_rng(0); R = np.array([rng.choice(np.frombuffer(b"0123456789ABCDEF", "u1"), 32) for _ in range(len(AG))], float); e1 = [mis(h, R).min() for _, _, h in S]; bk = [mis(h[::-1].copy(), AG).min() for _, _, h in S]
print("62 strings: best error, sorted:", np.sort([e[0] for e in e0]).round(1)[:12], "| against as many invented numbers:", np.sort(e1).round(1)[:5], "| backwards:", np.sort(bk).round(1)[:5])
