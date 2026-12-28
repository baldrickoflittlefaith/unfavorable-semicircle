"""python3 picverdict.py > picture-verdict.tsv: marks P1 (stated size) and P2 (block noise in flat pictures, half or less, colours within 3 levels) from picture.tsv; "used" = the copy in use is better."""
import csv
from pathlib import Path
H = Path(__file__).resolve().parent; u = {}; print("video\tother_copy\tcompared\tcolour_likeness\tcolour_difference\tflat\tP1\tP2\tnoise_used\tnoise_other\tdetail_used\tdetail_other")
for r in csv.DictReader(open(H / "picture.tsv", encoding="utf-8"), delimiter="\t"):
    if r["used"]: u[r["video"]] = r; continue
    if not r["colour_difference"]: print(r["video"], r["file"], r["compared"], "", "", "", "no frames", "", "", "", "", "", sep="\t"); continue
    a = [int(x) for x in u[r["video"]]["size"].split("x")]; b = [int(x) for x in r["size"].split("x")]
    p1 = "same" if a == b else "other" if b[0] * b[1] > a[0] * a[1] else "used"
    d, x, y, n = float(r["colour_difference"]), float(r["spread_used"]), float(r["spread"]), int(r["flat"])
    p2 = "no flat frames" if n == 0 else "colours differ" if d > 3 else "other" if y <= x / 2 and x > 0 else "used" if x <= y / 2 and y > 0 else "same"
    print(r["video"], r["file"], r["compared"], r["colour_likeness"], r["colour_difference"], n, p1, p2, r["spread_used"], r["spread"], r["detail_used"], r["detail"], sep="\t")
