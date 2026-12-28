"""fingerprint.py INDEX.txt DIR... : does the search index of any package end in the letters read in HULL? Prints the longest agreement of the ends. Run: python3 -I fingerprint.py index.txt DIR..."""
import sys, os, re, struct
t = [l for l in open(sys.argv[1]) if l.startswith('{"973"')][0].strip(); sk = re.sub(r"\d+", "N", t); best = []; n = 0; j = 0
for d in sys.argv[2:]:
    for r, _, fs in os.walk(d):
        for f in fs:
            b = open(r+"/"+f, "rb").read()
            if b[:4] != b"\xc1\x83\x2a\x9e": continue
            n += 1; v = struct.unpack_from("<i", b, 12)[0]; m = [m.group().decode("utf-16le") for m in re.finditer(rb'(?:[\x09\x0a\x0d\x20-\x7e]\0){100,}', b)]; m = [a for a in m if '"1":' in a]
            if not m: continue
            j += 1; a = max(m, key=len); same = len(os.path.commonprefix([a[::-1], t[::-1]])); s = len(os.path.commonprefix([re.sub(r"\d+", "N", a)[::-1], sk[::-1]])); best.append((same, s, max(map(int, re.findall(r'"(\d+)"', a))), v, f[:8]))
best.sort(reverse=True); print("packages %d, with an index %d; letters of the end that agree (of %d), most: %s" % (n, j, len(t), best[:4])); best.sort(key=lambda q: -q[1]); print("with the numbers left out (of %d signs), most: %s" % (len(sk), best[:6])); print("index ending at number 1043:", [q for q in best if q[2] == 1043]); print("at 1030 to 1056:", sum(1030 <= q[2] <= 1056 for q in best))
