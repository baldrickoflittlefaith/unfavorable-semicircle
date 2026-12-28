"""dwvw.py WORK: the three DWVW formats (soundfile's reader seeks, which this format refuses, so libsndfile is called directly). Adds the same test sounds as make.py."""
import sys, os, ctypes as C, ctypes.util, numpy as np
sys.argv = [sys.argv[0], sys.argv[1]]; import importlib.util
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "make.py")).read().split("for k, f in FILES.items():")[0]; exec(src)
L = C.CDLL(ctypes.util.find_library("sndfile"))
class I(C.Structure): _fields_ = [("frames", C.c_int64), ("rate", C.c_int), ("ch", C.c_int), ("fmt", C.c_int), ("sec", C.c_int), ("seek", C.c_int)]
L.sf_open.restype = C.c_void_p; L.sf_open.argtypes = [C.c_char_p, C.c_int, C.POINTER(I)]; L.sf_read_double.restype = C.c_int64; L.sf_read_double.argtypes = [C.c_void_p, C.c_void_p, C.c_int64]; L.sf_strerror.restype = C.c_char_p; L.sf_strerror.argtypes = [C.c_void_p]
for k, f in FILES.items():
    for s, q in (("dw12", 0x40), ("dw16", 0x41), ("dw24", 0x42)):
        i = I(0, 8000, 1, 0x40000 | q, 0, 0); h = L.sf_open(f.encode(), 0x10, C.byref(i))
        if not h: print(k, s, "NOT OPENED", L.sf_strerror(None)); continue
        p = np.zeros(FS*12+10); n = L.sf_read_double(h, p.ctypes.data, len(p)); p = np.clip(p[:n], -1, 1); print(k, s, n, "points, spread %.3f" % (p.std() if n else 0), flush=True)
        if n < 5000: continue
        np.save(f"{W}/snd/points_{k}-{s}.npy", p.astype("f4"))
        for how in SPEED: code(play(p, how), f"ours_{k}-{s}-{how}")
