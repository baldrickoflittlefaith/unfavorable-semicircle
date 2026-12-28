import csv, re
A = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"; P = "transcripts/"
def tw(k):
    d = {int(r["number"]): r["transcript"] for r in csv.DictReader(open(P + f"twitter/{k}.csv", encoding="utf-8")) if len(r["transcript"]) == 1}; return [d.get(i, "-") for i in range(max(d) + 1)]
S = {"NIL": list("".join(open(P + "nil.txt").read().split())), "POINT": list("".join(open(P + "point.txt").read().split())), **{k.upper(): tw(k) for k in ("lee", "el", "ria")}}
for k, t in S.items():
    for name, al in (("36 files", A), ("37 files, one between P and Q", A[:26] + "?" + A[26:])):
        ok = n = 0
        for i in range(55, len(t)):
            if "-" not in (t[i], t[i - 55], t[i - 34]): n += 1; ok += (al.index(t[i - 55]) - al.index(t[i - 34]) - al.index(t[i])) % len(al) in (0, 1)
        print(f"{k:6s}{name:32s}{ok} of {n}")
    open(f"analysis/nil-seed/{k}.txt", "w").write("".join(t))
