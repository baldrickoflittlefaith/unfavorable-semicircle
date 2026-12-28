"""Word counts of the page, and the numbers, links and addresses of the version in git that the present one lacks. Run from the project's top folder."""
import re, subprocess
P = "wiki/pages/first-channel/lock-sound.md"; new = open(P).read(); old = subprocess.run(["git", "show", "HEAD:" + P], capture_output=True, text=True).stdout
def body(t): return t.split("\n---\n", 1)[1]
def count(t, folds):
    t = body(t); t = t if folds else re.sub(r"(?s)<details.*?</details>", "", t); t = re.sub(r"(?s)```.*?```", "", t); t = re.sub(r"(?m)^::.*$", "", t); t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"\[\[[^\]|]*\|", "", t); t = re.sub(r"\]\([^)]*\)", "", t); return len([w for w in t.split() if re.search(r"\w", w)])
for n, t in (("old", old), ("new", new)): print(n, "words outside folds", count(t, 0), "| with folds", count(t, 1))
num = lambda t: set(re.findall(r"\d[\d,.:]*\d|\d", body(t))); print("numbers gone:", sorted(num(old) - num(new)))
lk = lambda t: set(re.findall(r"\[\[([^\]|]+)", t)) | set(re.findall(r"(?m)^::\w+ (\S+)", t)) | set(re.findall(r"\]\(([^)]+)\)", t)); print("links gone:", sorted(lk(old) - lk(new))); ev = lambda t: set(re.findall(r"(?m)^  - (\S+)", t)); print("evidence gone:", ev(old) - ev(new))
slug = lambda h: re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>|'", "", h).lower()).strip("-"); ids = lambda t: set(re.findall(r'id="([^"]+)"', t)) | {slug(h) for h in re.findall(r"(?m)^#+ (.*)$", t)}; print("addresses gone:", sorted(ids(old) - ids(new)))
