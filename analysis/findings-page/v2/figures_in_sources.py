"""For each row of the findings and ledger pages: does every figure of the row stand on a page or log entry that the row links to?
Usage: python3 -B analysis/findings-page/v2/figures_in_sources.py [PAGE ...]   Prints the figures that were not found."""
import glob, os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')
plain = lambda t: re.sub(r'<[^>]*>', '', re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', t))
pages = {p.split('/')[-1][:-3]: open(p).read() for p in glob.glob(ROOT + '/wiki/pages/*/*.md')}
slug = lambda h: re.sub(r'[^a-z0-9]+', '-', re.sub(r"[’'`.]", '', plain(h)).lower()).strip('-')
entries = {}
for n, t in pages.items():
    if n.startswith('test-log-'):
        for part in re.split(r'\n(?=###? )', t):
            if part.startswith('### '):
                entries[n, slug(part.split('\n')[0][4:])] = part
WORDS = dict(zip('one two three four five six seven eight nine ten eleven twelve thirteen'.split(), range(1, 14)))
def norm(t):
    t = plain(t).replace(',', '').replace('−', '-')
    return set(re.findall(r'\d+(?:\.\d+)?', t))
def main(names):
    for name in names:
        for l in pages[name].split('\n'):
            if not l.startswith('| ') or l.startswith(('| ---', '| Finding', '| Question')): continue
            src = ''
            for a, b in re.findall(r'\[\[([^|\]#]+)#?([^|\]]*)', l):
                if a.startswith('test-log-'):
                    src += entries.get((a, b)) or ''
                    if (a, b) not in entries: print('NO ENTRY', a, b)
                else: src += pages.get(a, '')
            miss = sorted(norm(l) - norm(src))
            if miss: print(f'{name}: {plain(l)[2:80]} ... {miss}')
if __name__ == '__main__': main(sys.argv[1:] or ['findings', 'findings-pictures', 'findings-sound', 'ledger', 'ledger-pictures', 'ledger-sound'])
