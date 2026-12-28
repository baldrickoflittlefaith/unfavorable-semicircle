"""Words of a wiki page outside folds, captions, tables and the head.  python3 analysis/dual-page/count.py FILE..."""
import re, sys
for f in sys.argv[1:]:
    t = open(f).read().split("---\n", 2)[2]; full = len(t.split()); t = re.sub(r"<details.*?</details>", "", t, flags=re.S); t = re.sub(r"```.*?```", "", t, flags=re.S); a = re.sub(r"^::.*$", "", t, flags=re.M); w = lambda s: len(re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]|\]\([^)]*\)|<[^>]*>", r" \1", s).split())
    print(f, "| all", full, "| outside folds and captions", w(a), "| of these in tables", w("\n".join(l for l in a.split("\n") if l.startswith("|"))))
