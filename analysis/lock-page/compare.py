"""Numbers, links, pictures and section addresses of an old page that are missing from new ones:  python3 compare.py OLD.md NEW.md [NEW2.md]"""
import re, sys
o = open(sys.argv[1]).read(); n = "\n".join(open(f).read() for f in sys.argv[2:])
for name, rx in (("numbers", r"\d[\d,.:]*\d|\d"), ("wiki links", r"\[\[[^\]|]+"), ("other links", r"\]\([^)#][^)]*\)"), ("addresses", r'id="[^"]+"'), ("files", r"^(?:::\w+|  -) (\S+)"), ("headings", r"^#+ .*?(?= <|$)")):
    a, b = (set(re.findall(rx, t, re.M)) for t in (o, n)); print(f"{name}: {len(a)} old, missing: {sorted(a - b)}")
