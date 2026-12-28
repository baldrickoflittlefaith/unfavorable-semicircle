"""Numbers, links and addresses of the old page (HEAD) that are missing from the new one.  python3 analysis/dual-page/compare.py [wiki/_site copies are not used]"""
import re, subprocess
P = "wiki/pages/second-channel/dual.md"; old = subprocess.run(["git", "show", "HEAD:" + P], capture_output=True, text=True).stdout; new = open(P).read()
for name, rule in (("numbers", r"(?<![\w./-])−?\d[\d,.:]*\d|(?<![\w./-])\d(?![\w])"), ("wiki links", r"\[\[([^|\]]+)"), ("other links", r"\]\(([^)]+)\)"), ("addresses", r'id="([^"]+)"'), ("headings", r"^#+ ([^<\n]+)"), ("pictures and views", r"^::\w+ ([^|\n]+)"), ("evidence", r"^  - (analysis/\S+)")):
    f = lambda t: {x.strip() for x in re.findall(rule, t, re.M)}; print(f"{name}: missing", sorted(f(old) - f(new)), "\n")
