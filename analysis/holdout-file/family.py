"""family.py ADPCM.so : which formats can give a pair of points that agree in 99 % of the records, change sides in 60 % and stand at the top in 35 to 55 %? Bare points of our own quiet stereo sounds."""
import sys, ctypes as C, numpy as np
L = C.CDLL(sys.argv[1]); u1 = np.ctypeslib.ndpointer(np.uint8, flags="C"); f4 = np.ctypeslib.ndpointer(np.float32, flags="C"); L.decode.argtypes = [C.c_int, u1, C.c_long, f4, C.c_int, C.c_int]; g = np.random.default_rng(2); n = 20000; best = {}
def alaw(b): b = b.astype(int) ^ 0x55; e = (b >> 4) & 7; m = b & 15; v = np.where(e == 0, m*16+8, (m*16+264) << np.maximum(e-1, 0)); return np.where(b & 128, v, -v)/32768
def ulaw(b): b = ~b.astype(int) & 255; e = (b >> 4) & 7; v = (((b & 15)*8+132) << e)-132; return np.where(b & 128, -v, v)/32768
def pts(nm, B):
    if nm == "unsigned 8 bit": return (B.astype(float)-128)/128
    if nm == "signed 8 bit": return B.view("i1")/128.
    if nm == "A-law": return alaw(B)
    if nm == "mu-law": return ulaw(B)
    c = np.stack([B >> 4, B & 15] if "high half" in nm else [B & 15, B >> 4], 1).ravel().astype("u1").copy(); o = np.zeros(len(c), "f4"); L.decode(int("IMA" in nm), c, len(c), o, 0, 0); return o/2048
F = ["unsigned 8 bit", "signed 8 bit", "A-law", "mu-law", "VOX, high half first", "VOX, low half first", "IMA, high half first", "IMA, low half first"]; t = 0
for lv in (2, 4, 8, 15, 30, 60):
    for lv2 in (0, lv, 90):
        for a, b in ((0, 0), (-.9, 0), (-1.4, .7), (-1.8, .9), (.8, .3)):
            x = g.normal(size=(n, 2)); x = x+a*np.roll(x, 1, 0)+b*np.roll(x, 2, 0); x = np.round(x/x.std(0)*[lv2, lv]).astype("<i2"); B = np.frombuffer(x.tobytes(), "u1"); t += 1
            for nm in F:
                p = pts(nm, B); p = p-(np.median(p) if nm in ("signed 8 bit",) else 0)
                for z in range(8 if "half" in nm else 4):
                    k = 8 if "half" in nm else 4; s = p > 0; c = s[z:len(s)-k+z]; c = c[:len(c)//k*k].reshape(-1, k); q = (np.mean(c[:, 0] == c[:, 1]), np.mean(c[1:, 0] != c[:-1, 0]), np.mean(c[:, 0])); sc = min(q[0]/.99, 1)*min(q[1]/.6, 1)*(1 if .35 <= q[2] <= .55 else .5)
                    if k == 8: d = c[:, ::4] if False else None
                    if sc > best.get(nm, (0,))[0]: best[nm] = (sc, *q, lv, lv2, a)
print(t, "sounds of ours; best of each format (agree, flip, at the top; level, level of the other channel, colour)")
for nm in F: b = best[nm]; print("%-22s %.3f %.2f %.2f  (%d, %d, %.1f)  %s" % (nm, *b[1:], "REACHES IT" if b[1] >= .99 and b[2] >= .6 and .35 <= b[3] <= .55 else "refused"))
