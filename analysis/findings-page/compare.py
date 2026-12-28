"""Compares Findings with an earlier version: links, addresses, figures and names that are gone.
Usage: git show HEAD:wiki/pages/research/findings.md > OLD; python3 -B analysis/findings-page/compare.py OLD NEW"""
import re, sys
a, b = (open(p).read() for p in sys.argv[1:3])
links = lambda t: set(re.findall(r'\[\[([^|\]]+)', t))
ids = lambda t: set(re.findall(r'id="([^"]+)"', t)) | {l.strip('# ').split(' <')[0] for l in t.split('\n') if l.startswith('##')}
plain = lambda t: re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', t)
figs = lambda t: set(re.findall(r'\d[\d,.]*\d|\d', plain(t)))
names = lambda t: set(re.findall(r'[A-Za-z_⊕][\w-]{3,}', plain(t)))
for what, f in (('links', links), ('headings and ids', ids), ('figures', figs), ('words', names)):
    print(what, 'gone:', sorted(f(a) - f(b)))
print('rows', *(sum(l.startswith('| ') and not l.startswith(('| Finding', '| ---')) for l in t.split('\n')) for t in (a, b)))
