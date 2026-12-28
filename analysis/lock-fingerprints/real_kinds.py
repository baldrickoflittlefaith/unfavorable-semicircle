"""Second look at check D: which true parts do tukkek's places touch, and is the kind ever the right one?
  nice python3 -I -B real_kinds.py LOCK.log Hearthstone.exe DOOM3.exe real_places.py > real_kinds.txt"""
import io, re, sys, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open(sys.argv[4]).read())
for w, title, d in (("H", "Hearthstone.exe", H), ("D", "DOOM3.exe", D)):
    sec, res = parts(d); T = [(q, t) for t, q, z in res if t in ("ICON DIRECTORY", "icon picture", "cursor picture", "bitmap")] + [(m.start(), "true JPG") for m in re.finditer(rb"\xff\xd8\xff[\xe0\xe1]..(JFIF|Exif)", d, re.S)]
    lo, hi = span(END, 0, w)[0], span(0, 0, w)[1]; heard = [t for q, t in T if lo <= q < hi]; print(title, "beginnings heard:", {k: heard.count(k) for k in sorted(set(heard))})
    n = {}
    for k, p, l in log:
        a, b = span(p, l, w)
        for t in {t for q, t in T if a - 16 <= q <= b + 16}: n[(k, t)] = n.get((k, t), 0) + 1; print(f"   {k} mark at {p / 480 // 60:.0f}:{p / 480 % 60:05.2f} touches the beginning of a {t}")
    print("   by kind:", n, "| right kind:", sum(v for (k, t), v in n.items() if (k, t) in (("JPG", "true JPG"), ("ICO", "ICON DIRECTORY"))))
cur = [q for t, q, z in parts(D)[1] if t == "cursor picture"]; b = np.frombuffer(D, "u1")
print("DOOM3.exe cursor pictures of 308 bytes:", sum(z == 308 for t, q, z in parts(D)[1] if t == "cursor picture"), "| distance between neighbours:", sorted(set(np.diff(sorted(cur)).tolist()))[:6], "bytes; 336 bytes =", round(336 * 32.697826 / 100, 1), "bits")
v = np.array([(b[q + 52:q + 180] == 0).mean() for q in cur]); u = np.array([(b[q + 180:q + 308] == 255).mean() for q in cur]); print("   share of 0 in the first half of the picture, mean", v.mean().round(2), "; of 255 in the second half", u.mean().round(2))
