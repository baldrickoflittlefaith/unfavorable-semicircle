"""How the BRILL labels spread over the 36 characters before and after the clips were matched to the recording, and how many
labels changed.  python3 -I analysis/log-checks/labels.py transcripts/retranscribed.csv
Chi-square compares the counts with an even spread; about 35 is expected for 36 characters."""
import collections, csv, sys
AL = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
R = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
print(len(R), "rows;", dict(collections.Counter(r["status"] for r in R)))
for name, rows in (("BRILL", [r for r in R if "BRILL" in r["title"]]), ("numbered", [r for r in R if "BRILL" not in r["title"]])):
    for col in ("old_transcript", "transcript"):
        c = collections.Counter(r[col].strip().upper() for r in rows); k = [c[a] for a in AL]; e = sum(k) / 36
        print(name, col, "one character:", sum(k), "| least and most used:", min(k), max(k), "| chi-square %.0f" % sum((x - e) ** 2 / e for x in k), "| blank:", c[""])
