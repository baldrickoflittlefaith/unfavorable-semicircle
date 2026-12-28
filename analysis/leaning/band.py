"""D of CHECKS.txt: the reading test of analysis/drawn-letters/brother_band.py on the corrected array.   nice PY -B analysis/leaning/band.py WORK > analysis/leaning/band.txt     WORK/pictures.npz: small_pictures.py. Every function is taken from the old script, unchanged."""
import sys; sys.path[:0] = ["analysis/drawn-letters"]
s = open("analysis/drawn-letters/brother_band.py").read(); i = s.index("a = pictures(W)"); j = s.index("; tt = lambda"); assert s.count("a = pictures(W)") == 1; assert s.count("c.half().cpu()") == 1
s = s.replace("c.half().cpu()", "c.half()       ")      # the drawings stay on the graphics card, to keep the program under 3 GB; same length, so that i and j hold
exec(s[:i] + "a = None" + s[j:s.index('test(a.astype(np.float32), 45, "THE BAND")')])      # up to and with the six planted words, in an empty part of the corrected picture
f = np.concatenate([full, full], 1); f = np.concatenate([f, f], 0).astype(np.float32); B = {"box 1 (decides), rows 84-223, columns 205-364": f[84:224, 205:365], "box 2, rows 52-231, columns 185-384": f[52:232, 185:385], "the old place, rows 340-479, columns 461-620": f[340:480, 461:621]}
for k, x in B.items():
    for d, y in (("45 degrees", x), ("the other 45 degrees", np.rot90(x))):
        y = np.ascontiguousarray(y); test(y, 45, f"{k}, {d}"); test(np.ascontiguousarray(y[:, ::-1]), 45, f"   control: the same mirrored before turning")
