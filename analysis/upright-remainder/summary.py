"""python3 summary.py > summary.txt : counts from films.tsv"""
import csv, os, collections
R = list(csv.DictReader(open(os.path.dirname(os.path.abspath(__file__)) + "/films.tsv"), delimiter="\t")); G = collections.OrderedDict()
for r in R: G.setdefault((r["form"], r["share"]), []).append(r)
md = lambda v: sorted(v)[len(v) // 2]
for (f, s), q in G.items():
    hit = [r for r in q if r["found"] == "1"]
    if f == "none": print(f"no candidate: {len(q)} films, FOUND {len(hit)}; highest E {max(float(r['webm_E']) for r in q):.3f} (WebM), {max(float(r['mp4_E']) for r in q):.3f} (MP4)"); continue
    good = [r for r in hit if r["webm_near"] == r["mp4_near"] == "1"]; print(f"{f}, share {s}: {len(q)} films, FOUND {len(hit)}, with the planted displacement {len(good)}, of these the form right {sum(r['form_right'] == '1' for r in good)}; middle E {md([float(r['webm_E']) for r in q]):.3f} (WebM), {md([float(r['mp4_E']) for r in q]):.3f} (MP4); highest wrong E {max(float(r['webm_wrong_max']) for r in q):.3f}, {max(float(r['mp4_wrong_max']) for r in q):.3f}")
