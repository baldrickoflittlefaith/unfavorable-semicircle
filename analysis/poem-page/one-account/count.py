"""Words of a wiki page, outside folded blocks and in all.   python3 -B analysis/poem-page/one-account/count.py PAGE.md ..."""
import re, sys
w = lambda s: len(re.sub(r"(?m)^::.*$|<[^>]+>|\]\([^)]*\)|\[\[[^|\]]*\|", " ", s).split())
for p in sys.argv[1:]: t = open(p).read().split("---\n", 2)[2]; print(p.split("/")[-1], w(re.sub(r"<details.*?</details>", "", t, flags=re.S)), "outside folds,", w(t), "in all")
