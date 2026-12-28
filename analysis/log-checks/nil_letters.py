"""Do the saved NIL clips say what the community transcript says?  python3 -I analysis/log-checks/nil_letters.py transcripts/twitter/nil.csv transcripts/nil.txt
The transcript has one character per NIL number, from 0. `*` stands for the "A, B, C" clip."""
import csv, re, sys
R = list(csv.DictReader(open(sys.argv[1], encoding="utf-8"))); T = re.sub(r"\s", "", open(sys.argv[2], encoding="utf-8").read())
same, other = 0, []
for r in R:
    n = int(r["number"]); a = r["transcript"]; b = T[n] if n < len(T) else "?"
    if a == b or (a in ("ABC", "") and b == "*"): same += 1
    else: other.append((n, "we hear " + (a or "nothing clear"), "they have " + b, r["all_heard"][:40]))
print(len(R), "clips; transcript length", len(T), "; same", same, "; different", len(other)); print(other[:20])
