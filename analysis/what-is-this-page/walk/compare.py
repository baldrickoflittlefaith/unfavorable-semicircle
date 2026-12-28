"""Numbers, links and addresses of the committed page that the present page lacks. Run from the project's top folder."""
import re, subprocess
P = "wiki/pages/start/what-is-this.md"; old = subprocess.run(["git", "show", "HEAD:" + P], capture_output=True, text=True).stdout; new = open(P).read()
slug = lambda h: re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]*>", "", h).lower()).strip("-")
for name, f in (("numbers", lambda t: set(re.findall(r"\d[\d,.]*\d|\d", re.sub(r"\]\([^)]*\)|\[\[[^]|]*", "", t)))), ("links", lambda t: set(re.findall(r"\[\[([^]|]*)|\]\((/[^)]*|http[^)]*)\)", t) and [a or b for a, b in re.findall(r"\[\[([^]|]*)|\]\((/[^)]*|http[^)]*)\)", t)])), ("addresses", lambda t: set(re.findall(r'id="([^"]*)"', t)) | {slug(h) for h in re.findall(r"^#+ (.*)$", t, flags=re.M)})):
    print(name, "| missing:", sorted(f(old) - f(new)), "| new:", sorted(f(new) - f(old)))
