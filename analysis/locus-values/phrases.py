"""phrases.py VDIR NAME...: known sentences scored against the values as in sentence.py (likeness of the A-law heights at every second value).
Controls: values backwards; low and high places swapped by one; values shuffled in blocks of 64 (whole blocks, order lost)."""
import sys, numpy as np; sys.path.insert(0, __file__.rsplit("/", 1)[0]); from decode import load, parity; from sentence import find
T = {"DOS": b"\x0e\x1f\xba\x0e\x00\xb4\x09\xcd\x21\xb8\x01\x4c\xcd\x21This program cannot be run in DOS mode.\r\r\n$\0\0\0\0\0\0\0", "WTF": b"const char *__cdecl WTF::getStringWithTypeName<class blink::"}
if __name__ == "__main__":
    for nm in sys.argv[2:]:
        lo = parity(sys.argv[1], nm); y = load(sys.argv[1], nm, lo); g = np.random.default_rng(1); z = y[:len(y)//64*64].reshape(-1, 64); z = z[g.permutation(len(z))].ravel()
        for k, t in T.items():
            r = find(y, t); par = np.arange(len(r)) % 2; hi = 1-lo; p = np.flatnonzero((r > .85) & (par == hi)); p = [int(i) for i in p if r[i] == r[max(0, i-9):i+9].max()]
            print(nm, k, "highest at high places %.3f" % r[par == hi].max(), "| hits over 0.85:", len(p), p[:4], "| luck: swapped places %.3f, backwards %.3f, blocks shuffled %.3f" % (r[par == lo].max(), find(y[::-1], t).max(), find(z, t).max()), flush=True)
