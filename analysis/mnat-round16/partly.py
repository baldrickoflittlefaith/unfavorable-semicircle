"""python3 -B partly.py > partly.tsv : the entries "checked in part" of ../mnat-round11/inventory.tsv, with what is open in each"""
import csv, os; H = os.path.dirname(os.path.abspath(__file__))
R = [r for r in csv.DictReader(open(H + "/../mnat-round11/inventory.tsv", encoding="utf-8"), delimiter="\t") if r["state"] == "checked in part"]
B, N, O, X, M = "closed before this round", "closed in this round", "open", "not testable with the files held", "still in part"
T = {}
for l in open(H + "/partly.txt", encoding="utf-8"):
    if l.strip() and l[0] != "#": k, *v = l.rstrip("\n").split("|"); T[k.strip()] = [x.strip() for x in v]
CODE = dict(B=B, N=N, O=O, X=X, M=M); print("id", "statement", "state after this round", "what is open or what closed it", "what would settle it", "value", "cost", sep="\t"); seen = {}
for r in R:
    i = r["id"]; s = r["text"].split(". ")[0][:150]
    if r["kind"] == "program file": v = ["B", "no statement of its own: the result it prints was compared under the finding it belongs to", "-", "low", "-"]
    else: v = T.pop(i)
    assert len(v) == 5, (i, v); seen[r["kind"] == "program file", v[0]] = seen.get((r["kind"] == "program file", v[0]), 0) + 1; print(i, s, CODE[v[0]], *v[1:], sep="\t")
assert not T, T
import sys; [print("program files" if a else "statements", CODE[b], n, sep=": ", file=sys.stderr) for (a, b), n in sorted(seen.items())]
