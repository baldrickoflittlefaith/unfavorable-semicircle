"""compare_versions.py: numbers, links and section addresses of the committed poem page that the present one lacks, and word counts.   python3 -B analysis/poem-page/compare_versions.py"""
import re, subprocess
P = "wiki/pages/creator/poem.md"; old = subprocess.run(["git", "show", "HEAD:" + P], capture_output=True, text=True, check=True).stdout; new = open(P, encoding="utf-8").read()
num = lambda s: set(re.findall(r"\d[\d,.]*\d|\d", s)); link = lambda s: set(re.findall(r"\[\[([^\]|]+)|\]\((https?[^)]+|#[^)]+)\)|^::\w+ (\S+)", s, re.M))
slug = lambda s: set(re.findall(r'id="([^"]+)"', s)) | {re.sub(r"[^a-z0-9]+", "-", re.sub(r"<.*?>|'", "", h).strip().lower()).strip("-") for h in re.findall(r"^##+ (.*)$", s, re.M)}
for n, f in (("numbers", num), ("links", link), ("addresses", slug)): print(n, "missing:", sorted(f(old) - f(new)), "\n   new:", sorted(f(new) - f(old)))
def words(s):
    s = s.split("---\n", 2)[2]; o = re.sub(r"<details.*?</details>", "", s, flags=re.S); c = lambda t: len(re.sub(r"^::evidence.*$|[|#*>]|<[^>]+>|---+", " ", t, flags=re.M).split()); return c(s), c(o)
print("words, and outside folds: before", words(old), "now", words(new))
for bad in ("don't", "isn't", " we ", " you "): print(bad, new.count(bad), end="; ")
