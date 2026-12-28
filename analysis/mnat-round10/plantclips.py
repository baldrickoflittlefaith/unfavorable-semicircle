"""plantclips.py WORK : TEST CASES made by this project, laid on single frames of short clips, coded again (H.264, same bytes a frame), judged as in clips.py at the limit in force for their season. Marks: CHECKS.txt"""
import os; os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from plants import *; from clips import groups, read
D = pathlib.Path(sys.argv[1]); LIM = {l.split("\t")[0]: float(l.split("\t")[4]) for l in open(D/"clips-groups.tsv")}; rng = np.random.default_rng(12); done = {l.split("\t")[0] for l in open(D/"plantclips.txt")} if (D/"plantclips.txt").exists() else set(); out = open(D/"plantclips.txt", "a"); (D/"pc").mkdir(exist_ok=True)
for name, L in groups().items():
    if name not in LIM or name in done: continue
    S = [L[i] for i in rng.permutation(len(L))[:500]]; r, who, st, e = read(D, S, "p"); cuts, sc = scale(r); sc = sc[0]; ok = [i for i in range(len(S)) if e[i][2] >= 40]
    if not ok: print(name, "no clip long enough", file=out, flush=True); continue
    jobs = [(s, l) for s in range(3) for l in range(len(LEV)) for _ in range(40)]; rng.shuffle(jobs); jobs = list(map(tuple, jobs)); made = []; at = []; crf = None; rate = []; i = 0
    while jobs and i < 420:
        f = S[ok[i % len(ok)]]; i += 1; codec, W, H, fps, du = info(f); x = cut(f, 0, 400, W, H); n = len(x)
        if n < 40: continue
        M = [word(W, H), ring(), np.ones((12, 12) if W >= 32 else (6, 6), bool)]; y = x.copy(); here = []; p = 8
        while p < n-8 and jobs and len(here) < 3:
            s, l = jobs.pop(); a = y[p, :W*H].reshape(H, W).astype(int); m = M[s]; j, k = rng.integers(0, H-m.shape[0]+1), rng.integers(0, W-m.shape[1]+1); b = a[j:j+m.shape[0], k:k+m.shape[1]]; b[m] += round(LEV[l]*219/255)*(1 if np.median(b[m]) < 126 else -1); y[p, :W*H] = np.clip(a, 0, 255).reshape(-1); here.append((p, s, l)); p += int(rng.integers(20, 34))
        o = D/"pc"/("%d.mp4" % len(made)); want = os.path.getsize(f)*0+size(f, 0, 100000); base = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", "%dx%d" % (W, H), "-r", "30", "-i", "-", "-c:v", "libx264", "-threads", "1", "-pix_fmt", "yuv420p"]
        if crf is None:   # quality at which this season's clips, without anything laid on, come out at their own bytes a frame
            q = []
            for g in ok[:5]:
                z = cut(S[g], 0, 400, W, H); w = size(S[g], 0, 100000); lo, hi = 5., 50.
                for _ in range(6):
                    c = (lo+hi)/2; subprocess.run(base+["-crf", "%.1f" % c, str(o)], input=z.tobytes()); lo, hi = (c, hi) if size(o, 0, 100000) > w else (lo, c)
                q.append((lo+hi)/2)
            crf = float(np.median(q))
        subprocess.run(base+["-crf", "%.1f" % crf, str(o)], input=y.tobytes()); rate.append(size(o, 0, 100000)/want); made.append(str(o)); at.append(here)
    r, who, st, e = read(D, made, "p"); z = height(r["s"], cls(r), sc); hit = {}
    for c, h in enumerate(at):
        for p, s, l in h:
            if p < e[c][2]: q = z[st[c]+p]; hit.setdefault((s, l), []).append((q.max(), int(q.argmax())))
    print("%s\tlimit %.2f\tquality %.0f\tbytes made/asked %.2f\tfaintest %s\t%s" % (name, LIM[name], crf, np.median(rate), [least(hit, LIM[name], s) for s in range(3)], table(hit, LIM[name])), file=out, flush=True)
    for q in made: os.unlink(q)
