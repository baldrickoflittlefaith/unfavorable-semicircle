"""Tables from the scans. python3 analysis/under-black/table.py SCANFOLDER REMAKEFOLDER     writes counts.tsv, groups.tsv, inside.tsv, composites.tsv"""
import hashlib, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure as M
from remake import PICTURES
here = os.path.dirname(os.path.abspath(__file__)); A, B = sys.argv[1:3]
ROW = {"LOYAL": 256, "JALVINSACH": 1000, "RAPID": 500, "GOLDEN": 769, "HARVEST": 750, "RELOCK": 197.368, "LOCK": 197.368, "BRING": 147, "BRILL 49999": 789.5, "BROAD": 1000, "BROTHER": 667.8, "CLEAN": 495.5, "PORT": 398.4, "RUN": 538.8, "NODE": 838.8, "CFO": 438, "GEN": 288}  # saved frames in a row
rows = [l.rstrip("\n").split("\t") for l in open(here + "/videos.tsv", encoding="utf-8")][1:]
key = lambda f: hashlib.sha1(f.encode()).hexdigest()[:16] + ".npz"
name = lambda r: r[1].rsplit(".", 1)[0]
def load(d, r): return np.load(f"{d}/{key(r[3])}") if os.path.exists(f"{d}/{key(r[3])}") else None
def fmt(a, ks): return "\t".join("" if a is None else f"{a[k]:.3f}" if isinstance(a[k], float) else str(a[k]) for k in ks)
if __name__ == "__main__":
    single = lambda r: "single" in r[0] or r[1].startswith("RATE") or r[0] == "third channel"
    G = {}; T = open(here + "/counts.tsv", "w"); I = open(here + "/inside.tsv", "w"); C = open(here + "/composites.tsv", "w")
    T.write("group\tvideo\tcodec\tframes\tlowest\thighest\t% of pixels under 16\t% over 235\t% of frames with some under 16\t% over 235\t% of U or V outside 16-240\tremake: % under 16\t% over 235\n")
    ki = ["share", "places", "neighbors", "z", "halves", "span", "deepest", "out"]; kc = ["black", "deepest", "spread", "row", "score", "score_z", "rest", "rest_z", "chance", "out"]
    I.write("video\tend\t" + "\t".join(ki) + "\t" + "\t".join("remake " + k for k in ki) + "\tremainders alike\taverages alike\n"); C.write("video\tend\t" + "\t".join(kc) + "\t" + "\t".join("remake " + k for k in kc) + "\n"); join = {}
    for r in rows:
        if "BERING" in r[1]: continue
        z = load(A, r); y = load(B, r)
        if z is None: continue
        lo, hi = 100 * z["lo_count"].mean(), 100 * z["hi_count"].mean(); s = G.setdefault(r[0], []); s.append((lo, hi, z["ext"][:, 0].min(), z["ext"][:, 1].max(), len(z["ground"])))
        T.write("\t".join([r[0], name(r), str(z["codec"]), str(len(z["ground"])), str(z["ext"][:, 0].min()), str(z["ext"][:, 1].max()), f"{lo:.4f}", f"{hi:.4f}", f"{100 * (z['lo_count'] > 0).mean():.1f}", f"{100 * (z['hi_count'] > 0).mean():.1f}", f"{100 * z['uv'].mean():.4f}"] + ([f"{100 * y['lo_count'].mean():.4f}", f"{100 * y['hi_count'].mean():.4f}"] if y is not None else ["", ""])) + "\n")
        fam = r[0].split(", ")[-1]; n = name(r).replace("♐", "").strip()
        if single(r) or fam in ("BROAD", "BROTHER", "CLEAN"):
            for k in ("lo_", "hi_"):
                a = M.inside(z, k); b = M.inside(y, k) if y is not None else None
                if a:
                    u = v = np.nan
                    if b: p, q = M.maps(z, k), M.maps(y, k); u, v = M.corr(p[2].ravel(), q[2].ravel()), M.corr(p[0].ravel(), q[0].ravel())
                    I.write(f"{name(r)}\t{'under black' if k == 'lo_' else 'over white'}\t{fmt(a, ki)}\t{fmt(b, ki)}\t{u:.3f}\t{v:.3f}\n")
        if fam in ("BROAD", "BROTHER", "CLEAN"):
            num = n.split("-")[0].split(" ")[1]
            if num.isdigit(): join.setdefault(fam, {}).setdefault(int(num), (z["ground"], None if y is None else y["ground"]))
        elif single(r) and not n.startswith(PICTURES) and np.median(z["ground"][:, 2]) > .85: join[name(r)] = {0: (z["ground"], None if y is None else y["ground"])}
    for n, d in join.items():
        L = next((v for k, v in ROW.items() if n.replace("♐", "").strip().startswith(k)), None); d = [d[i] for i in sorted(d)]; g = np.concatenate([x[0] for x in d]); h = None if any(x[1] is None for x in d) else np.concatenate([x[1] for x in d])
        for k in ("lo_", "hi_"):
            a = M.composite(g, k, L); b = M.composite(h, k, L) if h is not None else None
            if a: C.write(f"{n}\t{'under black' if k == 'lo_' else 'over white'}\t{fmt(a, kc)}\t{fmt(b, kc)}\n")
            C.flush()
    with open(here + "/groups.tsv", "w") as f:
        f.write("group\tvideos read\tframes\twith pixels under 16\twith pixels over 235\tmiddle % under 16\tlargest\tmiddle % over 235\tlargest\tlowest value\thighest\n")
        for g, s in G.items(): s = np.array(s, float); f.write(f"{g}\t{len(s)}\t{int(s[:, 4].sum())}\t{(s[:, 0] > 0).sum()}\t{(s[:, 1] > 0).sum()}\t{np.median(s[:, 0]):.3f}\t{s[:, 0].max():.3f}\t{np.median(s[:, 1]):.3f}\t{s[:, 1].max():.3f}\t{s[:, 2].min():.0f}\t{s[:, 3].max():.0f}\n")
