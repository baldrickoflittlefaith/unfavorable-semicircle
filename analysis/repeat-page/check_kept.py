"""Is anything of the old "Repeating the work" lost? Compares numbers, links and section addresses of the committed page with
the present pages and prints what is missing.   python3 -I analysis/repeat-page/check_kept.py [COMMIT]"""
import re
import subprocess
import sys

at = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
old = subprocess.run(["git", "show", at + ":wiki/pages/start/repeat.md"], capture_output=True, text=True, check=True).stdout
page = open("wiki/pages/start/repeat.md").read()
new = page + open("wiki/pages/start/downloading.md").read()
subject = "".join(open(f"wiki/pages/{p}.md").read() for p in ("second-channel/breadth", "creator/poem"))


def numbers(t):
    return set(re.findall(r"\d[\d,]*(?:\.\d+)?", t))


def links(t):
    return set(re.findall(r"\[\[([^\]|]+)", t)) | set(re.findall(r"\]\(([^)]+)\)", t)) | set(re.findall(r"^::\w+ (\S+)", t, re.M))


def anchors(t):
    heads = re.findall(r"^#+ (.*)$", t, re.M)
    plain = {re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]*>", "", h).lower()).strip("-") for h in heads}
    return set(re.findall(r'id="([^"]+)"', t)) | plain


print("numbers nowhere:", sorted(numbers(old) - numbers(new + subject)))
print("numbers only on the subject's page:", sorted(numbers(old) - numbers(new)))
print("links gone:", sorted(links(old) - links(new)))
print("addresses gone from repeat:", sorted(anchors(old) - anchors(page)))
used = subprocess.run(["grep", "-rhoE", r"\[\[repeat#[a-z0-9-]+", "wiki/pages"], capture_output=True, text=True).stdout
print("addresses used and missing:", sorted({u.split("#")[1] for u in used.split()} - anchors(page)))


def words(t):
    t = re.sub(r"^---.*?^---$", "", t, count=1, flags=re.S | re.M)
    outside = re.sub(r"<details.*?</details>", "", t, flags=re.S)
    return len(t.split()), len(outside.split()), len(re.sub(r"```.*?```", "", outside, flags=re.S).split())


for name, t in (("old", old), ("new repeat", page), ("downloading", new[len(page):])):
    print(f"{name}: %d words, %d outside folds, %d of them outside the printed blocks" % words(t))
