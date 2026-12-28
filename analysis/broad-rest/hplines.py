"""hplines.py HP.tsv : the windows of hp.py joined to lines and gaps."""
import sys
R = 4419.1909; w = float(sys.argv[2]) if len(sys.argv) > 2 else 1.854; L = [l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; cur = None; out = []
for t, f, o, v, on, snd in L:
    t = float(t); o = float(o); key = round(o-t*R) if on == "1" else None; k = (f, key) if key is not None else ("-", None)
    if cur and k[0] == cur[0] and (key is None or abs(key-cur[1]) <= 1): cur[3] = t+w; cur[4].append(float(v)); cur[6] = o+int(w*R+.5)
    else: cur = [k[0], key, t, t+w, [float(v)], o, o+int(w*R+.5)]; out.append(cur)
for f, key, a, b, v, p, q in out: v.sort(); print("%8.2f %8.2f %6.1f s  %-30s %8s to %8s  line %9s  median %.2f" % (a, b, b-a, f if f != "-" else "(none)", int(p) if f != "-" else "", int(q) if f != "-" else "", key if f != "-" else "", v[len(v)//2]))
