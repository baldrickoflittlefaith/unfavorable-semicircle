"""cookie.py FILE.bin...: in 64-bit Windows code many functions begin by loading one fixed number, "mov rax,[rip+d]; xor rax,rsp" = 48 8B 05 d32 48 33 C4. All reach one address, so place + 7 + d is one number for the whole program.
Letters 40-7F and C0-FF are blurred by the coding, so 48 may be any of 40-5F and C4 any of C0-DF. Luck: the same with the constant bytes looked for one place further on (05 -> next)."""
import sys, numpy as np
for f in sys.argv[1:]:
    b = np.fromfile(f, "u1").astype("i8"); g = lambda k: b[k:len(b)-12+k]; A = lambda x: (x >= 0x40) & (x < 0x60); C = lambda x: (x >= 0xc0) & (x < 0xe0); near = lambda x, v: np.abs(x-v) <= 1
    i = np.flatnonzero(A(g(0)) & near(g(1), 0x8b) & near(g(2), 5) & A(g(7)) & near(g(8), 0x33) & C(g(9))); d = b[i+3]+(b[i+4] << 8)+(b[i+5] << 16)+(b[i+6] << 24); s = i+7+d; s = s[s < 1 << 28]; o = []
    if len(s):
        h = np.bincount(s >> 12); k = int((h[:-1]+h[1:]).argmax()) if len(h) > 1 else 0; w = s[(s >> 12 >= k) & (s >> 12 <= k+1)]; j = np.argsort(np.bincount(w-w.min()))[-1]+w.min(); print(f.split("/")[-1], "matches", len(i), "| one address (8 KB):", len(w), "| most common", int(j), "median", int(np.median(w)), "| next best place", int(np.sort(h)[-3]) if len(h) > 3 else 0)
    else: print(f.split("/")[-1], "matches", len(i))
