"""Adds up the partial results of extrude.py. python3 extrude_sum.py PARTIAL.jsonl"""
import sys, json
D = [json.loads(l) for l in open(sys.argv[1])]; N = sum(d["runs"] for d in D); t = lambda k: sum(d[k] for d in D); L = {}
for d in D:
    for k, v in d["lists"].items(): L[k] = L.get(k, 0) + v
print("Blender", D[0]["version"], "runs", N, "in", len(D), "processes"); print("stretches of the list (corners on the new level, faces):", L)
print("both 1,024 in the 2.78 order of the square:", t("order"), "of", N); print("128 sides in STEM's order up to where the round starts:", t("turned"), "of", N); print("128 sides exactly STEM's:", t("exact"), "of", N)
print("first run's sides:", D[0]["sides0"]); print("corners of first upper face, first lower face, first side:", D[0]["corners0"])
