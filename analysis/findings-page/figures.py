"""For each row of Findings: figures and names in the row that stand in none of the pages it links to.
Usage: python3 -B analysis/findings-page/figures.py [findings.md]"""
import re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from targets import pages
norm = lambda s: s.replace(',', '').replace('\u202f', '').replace('\u2212', '-').lower()
f = sys.argv[1] if len(sys.argv) > 1 else pages['findings']
for k, l in enumerate(open(f).read().split('\n'), 1):
    if not l.startswith('| ') or l.startswith(('| Finding', '| ---')): continue
    links = {n for n, _ in re.findall(r'\[\[([\w-]+)(#[^|\]]+)?', l)}
    text = norm('\n'.join(open(pages[n]).read() for n in links if n in pages))
    vis = re.sub(r'\[\[([^|\]]*)\|([^\]]*)\]\]', r'\2', l); vis = re.sub(r'\[\[([^\]]*)\]\]', r'\1', vis)
    miss = [n for n in re.findall(r'\d[\d,.:]*\d|\d', vis) if not re.search(r'(?<![\d.])' + re.escape(norm(n)) + r'(?!\d)', text)]
    known = vis.split('|')[-2]
    names = [n for n in re.findall(r"\b(?:[A-Za-z_]*\d[\w]*|[A-Z][\w-]+(?: F)?|[a-z]+(?='s fractals)|twig|extra|turnsphere|tomasfra|inkfish|noxxy|kingrodian|unfavorablist|hellajt|vanjac|piecat|tukkek|melezov|electrojustin|mdw|jshchstan|alexbassguy|its_safer_indoors)\b", known) if norm(n) not in text]
    if miss or names: print(k, vis[2:60], '| figures:', miss, '| names:', names)
