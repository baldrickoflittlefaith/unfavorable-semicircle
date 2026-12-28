"""Search of CHECKS.txt, part 2.   python -B scan.py FOLDER [LIST.tsv]   writes FOLDER/ID.tsv for each soundtrack: finds of the phrase and the two decoys with shape 0.17 or more; first line: seconds searched on each side.
Sides: 0 left, 1 right, 2 left minus right. Blocks of 380 s that overlap by 19 s. The last column says how many places went without the wave stage because a block had more than 40."""
import sys, threading, queue; from lib import *
W = Path(sys.argv[1]); W.mkdir(exist_ok=True); L = [l.rstrip("\n").split("\t") for l in open(sys.argv[2] if len(sys.argv) > 2 else P / "analysis/side-difference/list.tsv")]; OV = 19
def blocks(f, ch):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(f), "-map", "0:a:0", "-ar", str(SR), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE); keep = np.zeros((0, ch), "f4"); t = 0
    while True:
        b = p.stdout.read((BLOCK * SR - len(keep)) * 4 * ch); b = b[:len(b) // (4 * ch) * 4 * ch]; a = np.frombuffer(b, "<f4").reshape(-1, ch)
        if not len(a): break
        x = np.concatenate([keep, a]); yield t / SR, x; keep = x[-OV * SR:].copy(); t += len(x) - len(keep)
    p.wait()
def feed(q):
    for l in L:
        if (W / (l[0] + ".tsv")).exists(): continue
        ch = int(l[2]); q.put((l, "start", 0))
        try:
            for t, x in blocks(P / l[4], ch): q.put((l, t, x))
        except Exception as e: q.put((l, "error", str(e)))
        q.put((l, "end", 0))
    q.put(None)
M = Detector(sources()[0]); M.least = FLOOR; q = queue.Queue(1); threading.Thread(target=feed, args=(q,), daemon=True).start(); n = 0; t0 = time.time(); total = 0
while (i := q.get()) is not None:
    l, t, x = i
    if isinstance(t, str) and t == "start": rows = []; secs = [0, 0, 0]; cut = 0; continue
    if isinstance(t, str) and t == "error": print("error", l, x, flush=True); continue
    if isinstance(t, str):
        with open(W / (l[0] + ".tsv"), "w") as f:
            print("#", *("%.1f" % s for s in secs), cut, l[4], sep="\t", file=f)
            for r in sorted(rows, key=lambda r: (r[1], -float(r[2]))): print(*r, sep="\t", file=f)
        n += 1; total += sum(secs)
        if n % 20 == 0: print(n, "%.1f h of sides" % (total / 3600), "%.0f s" % (time.time() - t0), flush=True)
        continue
    A = [(0, x[:, 0])]
    if x.shape[1] == 2:
        d = x[:, 0] - x[:, 1]
        if d.std() > 1e-3 * max(1e-9, x.std()): A += [(1, x[:, 1]), (2, d)]
    for s, y in A:
        if y.std() < 3e-5: continue
        new = len(y) / SR - (OV if t else 0); secs[s] += new; y = np.pad(y, (4410, max(0, int(.7 * SR) - len(y)))).astype("f4"); r, c = M.look(np.ascontiguousarray(y)); cut += c
        rows += [(s, r_[0], "%.4f" % r_[1], "%.2f" % (r_[2] + t - .1), r_[3], "%.4f" % r_[4], "%.4f" % r_[5], r_[6], "%.4f" % r_[7], "%.4f" % r_[8]) for r_ in r]
print("done", n, "%.1f h" % (total / 3600), "%.0f s" % (time.time() - t0))
