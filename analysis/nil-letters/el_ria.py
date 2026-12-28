"""EL and RIA by the recipe of .NET's Random with a 37th file that is never heard. Rules: CHECKS.txt.   python3 -B el_ria.py PROJECT > el_ria.txt"""
import csv, sys, collections as C
A = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
for k in ("el", "ria"):
    R = {int(q["number"]): q["transcript"] for q in csv.DictReader(open(f"{sys.argv[1]}/transcripts/twitter/{k}.csv", encoding="utf-8"))}; n = [i for i in R if i - 55 in R and i - 34 in R]
    print(k.upper(), len(n), "sums; with 36 files the misses by size:", dict(sorted(C.Counter((A.index(R[i - 55]) - A.index(R[i - 34]) - A.index(R[i])) % 36 for i in n).items())))
    f = lambda c, g: A.index(c) + (A.index(c) >= g); r = sorted(((sum((f(R[i - 55], g) - f(R[i - 34], g) - f(R[i], g)) % 37 <= 1 for i in n), g) for g in range(37)), reverse=True)
    print("   37 files, the unheard one at place g (from 0): obeying, g:", r[:4]); g = r[0][1]; print("   place", g, "lies between", A[g - 1], "and", A[g] if g < 36 else "the end"); print("   exceptions:", [i for i in n if (f(R[i - 55], g) - f(R[i - 34], g) - f(R[i], g)) % 37 > 1])
    for nm, s in (("held", n), ("not held", [i for i in range(max(R) + 1) if i not in R and i - 55 in R and i - 34 in R])):
        h = sum(g in ((d := f(R[i - 55], g) - f(R[i - 34], g)) % 37, (d - 1) % 37) for i in s); print(f"   numbers {nm} with both earlier signs known: {len(s)}; the unheard file is one of their two allowed signs in {h}, even letters give {len(s) * 2 / 37:.1f}")
