"""clips.py WORK : the short clips of the spoken and numbered series, all that are held. The clips of a season (or series) are judged together, 500 at a time; from every measure the clip's own fourth highest value is taken first, so that a frame must stand out in its own clip.
Writes WORK/clips.tsv (as sweep.py) and WORK/clips-groups.tsv. Run from the project folder. Marks: CHECKS.txt"""
import os; os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, subprocess, pathlib, gzip, csv, glob, collections, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from judge import *
C = 2.5; TOP = 40
def groups():
    S = {r["youtube_id"]: r["season"] for r in csv.DictReader(gzip.open("analysis/hunt/kept/videos-first-version.csv.gz", "rt")) if r["series"] == "unnamed"}; G = collections.OrderedDict()
    for f in sorted((p for p in glob.glob("archive-org/first-channel-clips/original/*.*") if p.endswith((".mp4", ".webm", ".mkv")))): G.setdefault("Season "+S.get(pathlib.Path(f).stem[-11:], "unknown"), []).append(f)
    G["BRILL"] = sorted(glob.glob("archive-org/first-channel-clips/brill/*.*"))
    for d in sorted(glob.glob("archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/*/")): G[pathlib.Path(d).name] = sorted(p for p in glob.glob(d+"*") if p.endswith((".mp4", ".webm", ".mkv")))
    for f in sorted(glob.glob("archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/*.mp4")): G[pathlib.Path(f).stem.strip("♐ ")] = [f]
    return G
def read(D, L, tag="c"):
    """-> records with each clip's fourth highest value taken off, number of the clip for each record, sizes"""
    (D/(tag+".list")).write_text("\n".join(L)+"\n"); e = subprocess.run([str(D/"frames"), "-l", str(D/(tag+".list")), str(D/(tag+".st"))], capture_output=True, text=True, stdin=subprocess.DEVNULL).stderr.strip().split("\n"); e = [tuple(map(int, l.split()[-4:])) for l in e if len(l.split()) == 4 and l.replace(" ", "").isdigit()]; r = np.fromfile(D/(tag+".st"), DT); assert len(e) == len(L), (len(e), len(L)); n = np.array([a[2] if a[2] >= 3 else 0 for a in e]); assert n.sum() == len(r), (n.sum(), len(r)); st = np.r_[0, n.cumsum()]; who = np.repeat(np.arange(len(L)), n)
    for a, b in zip(st[:-1], st[1:]):
        if b > a: s = r["s"][a:b].astype(int); r["s"][a:b] = np.clip(s-(np.partition(s, -4, axis=0)[-4] if b-a >= 12 else np.median(s, 0).astype(int)), 0, 65535); r["key"][a:b][:2] = 1; r["key"][a:b][-2:] = 1
    return r, who, st, e
if __name__ == "__main__":
    D = pathlib.Path(sys.argv[1]); done = {l.split("\t")[0] for l in open(D/"clips-groups.tsv")} if (D/"clips-groups.tsv").exists() else set(); out = open(D/"clips.tsv", "a"); g = open(D/"clips-groups.tsv", "a")
    for name, L in groups().items():
        if name in done: continue
        P = []; N = 0; lost = 0; cnt = 0
        for a in range(0, len(L), 500):
            r, who, st, e = read(D, L[a:a+500]); N += len(r); lost += sum(1 for q in e if q[2] < 3)
            if not len(r): continue
            m, w = units(r); i = np.flatnonzero(m > C); cnt += len(i); P += [(float(m[k]), L[a+who[k]], int(r["n"][k]), float(r["t"][k]), int(r["key"][k]), int(w[k]), int(st[who[k]+1]-st[who[k]])) for k in i]
        P.sort(reverse=True); lim = max(C, P[TOP][0] if len(P) > TOP else 0); by = collections.OrderedDict()
        for q in P[:TOP]: by.setdefault(q[1], []).append(q)
        for f, q in by.items(): out.write("%s\t%d\t0\t%.3f\t0\t%d\t%s\n" % (f, q[0][6], lim, len(q), ";".join("%d,%.3f,%d,%.2f,%d" % (k[2], k[3], k[4], k[0], k[5]) for k in q)))
        g.write("%s\t%d\t%d\t%d\t%.3f\t%d\n" % (name, len(L), lost, N, lim, cnt)); g.flush(); out.flush()
