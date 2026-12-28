"""joint_fields.py HEADS : the order and sizes of the fields of named joints in public Blueprints, by version: do 4.6 and 4.7 differ at all? Run: python3 -I joint_fields.py HEADS"""
import sys, os, struct, collections, importlib.util
sp = importlib.util.spec_from_file_location("u", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "season15", "ue4", "uasset.py")); u = importlib.util.module_from_spec(sp); sp.loader.exec_module(u)
H = sys.argv[1]; T = collections.defaultdict(lambda: collections.defaultdict(collections.Counter)); J = (b"InVec", b"X", b"bSweep", b"SweepHitResult", b"NewLocation", b"self")
for f in os.listdir(H):
    if "." in f: continue
    b = open(H+"/"+f, "rb").read()
    if b[:4] != b"\xc1\x83\x2a\x9e": continue
    v = struct.unpack_from("<i", b, 12)[0]
    if v not in (385, 401, 413, 434, 451, 482) or b"K2Node" not in b: continue
    try: N = u.parse(b)["names"]
    except Exception: continue
    if "PinName" not in N or "StrProperty" not in N: continue
    head = struct.pack("<iiii", N.index("PinName"), 0, N.index("StrProperty"), 0); i = b.find(head)
    while i >= 0:
        try:
            p = i; s = []; n = struct.unpack_from("<i", b, i+24)[0]; nm = b[i+28:i+28+n-1] if 0 < n < 40 else b""
            while nm in J and p+24 < len(b):
                a, _, t, _, size, _ = struct.unpack_from("<iiiiii", b, p)
                if not (0 <= a < len(N) and 0 <= t < len(N)) or N[a] == "None": break
                extra = 8 if N[t] in ("StructProperty", "ByteProperty", "ArrayProperty") else 1 if N[t] == "BoolProperty" else 0
                if N[t] == "StructProperty" and v >= 441: extra += 16
                s.append(N[a]); p += 24+extra+size
            if s: T[nm][v]["PinName" if len(s) == 1 else " ".join(s)] += 1
        except struct.error: pass
        i = b.find(head, i+1)
for j in J:
    print(j.decode())
    for v in sorted(T[j]): print("  version %d, %d joints: %s" % (v, sum(T[j][v].values()), "; ".join("%s (%d)" % q for q in T[j][v].most_common(2))))
