"""Prints the passage that each link of the Findings page leads to.
Usage: python3 -B analysis/findings-page/targets.py FIRST LAST [LETTERS]   (line numbers of findings.md)
For a link to a page: its summary and the rows of its table of certainties. For a link to a heading: the start of that section."""
import re, sys, glob, os
root = os.path.join(os.path.dirname(__file__), '../../wiki/pages')
pages = {os.path.basename(p)[:-3]: p for p in glob.glob(root + '/*/*.md')}
slug = lambda t: re.sub(r'[\s-]+', '-', re.sub(r'[^\w\s-]', '', re.sub(r'<[^>]+>|[*`]', '', re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', t)).lower()).strip()).strip('-')
def passage(name, part, n):
    if name not in pages: return '?? no such page'
    t = open(pages[name]).read()
    if not part:
        s = re.search(r'^summary: (.*)$', t, re.M)
        rows = [l[:420] for l in t.split('\n') if l.startswith('|') and re.search(r'[Pp]roven|[Ll]ikely', l)][:9]
        return (s.group(1) if s else '') + '\n' + '\n'.join(rows)
    ls = t.split('\n')
    for i, l in enumerate(ls):
        if f'id="{part}"' in l or (l.startswith('#') and slug(l.lstrip('#')) == part):
            return '\n'.join(x for x in ls[i:i+40] if x.strip())[:n]
    return '?? no such heading'
if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 1100
    seen = set()
    for k, l in enumerate(open(pages['findings']).read().split('\n'), 1):
        if a <= k <= b:
            print(f'\n######## {k}: {l}')
            for name, part in re.findall(r'\[\[([\w-]+)(?:#([^|\]]+))?', l):
                if (name, part) in seen: continue
                seen.add((name, part)); print(f'\n--- {name}#{part}\n' + passage(name, part, n))
