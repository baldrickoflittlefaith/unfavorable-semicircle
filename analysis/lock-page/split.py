"""Not a measurement: takes passages of the old page on LOCK word for word into the page on its soundtrack, so that no figure or link is typed anew.
  python3 analysis/lock-page/split.py OLD_LOCK.md TEMPLATE.md > wiki/pages/first-channel/lock-sound.md
A line "@@ first words ... last words" of the template is replaced by the old text from the first to the last."""
import re, sys
old = open(sys.argv[1]).read()
def take(m):
    if " ... " not in m.group(1): assert m.group(1) in old; return m.group(1)
    a, b = m.group(1).split(" ... "); i = old.index(a); assert old.count(a) == 1, a; j = old.index(b, i) + len(b); return old[i:j]
print(re.sub(r"^@@ (.*)$", take, open(sys.argv[2]).read(), flags=re.M), end="")
