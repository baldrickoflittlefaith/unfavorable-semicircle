"""Numbers, links and section addresses of the committed page that are missing from the present one.   python3 -B analysis/third-channel-page/walk/compare.py"""
import re, subprocess
f = "wiki/pages/disputed/third-channel.md"; old = subprocess.run(["git", "show", "HEAD:" + f], capture_output=True, text=True).stdout; new = open(f).read()
slug = lambda h: re.sub(r"[^a-z0-9]+", "-", re.sub(r"<.*?>", "", h).lower()).strip("-")
for n, g in (("addresses", lambda t: set(re.findall(r'id="([^"]+)"', t)) | {slug(h) for h in re.findall(r"(?m)^#+ (.*)$", t)}), ("links", lambda t: set(re.findall(r"\[\[([^\]|]+)", t)) | set(re.findall(r"\]\(([^)]+)\)", t)) | set(re.findall(r"(?m)^::\w+ (\S+)", t))), ("numbers", lambda t: set(re.findall(r"\d[\d.,:]*\d|\d", re.sub(r"\]\([^)]*\)|\[\[[^\]|]*", "", t))))):
    print(n, "missing:", sorted(g(old) - g(new)))
