"""Counts the words of wiki pages outside folded blocks, tables and captions apart. usage: words.py PAGE.md ..."""
import re, sys
for f in sys.argv[1:]:
    t = open(f).read().split('---\n', 2)[2]
    total = len(t.split())
    t = re.sub(r'<details.*?</details>', '', t, flags=re.S)
    t = re.sub(r'\[\[([^\]|]*\|)?([^\]]*)\]\]', r'\2', t)
    t = re.sub(r'\]\([^)]*\)', ']', t); t = re.sub(r'<[^>]+>', '', t)
    tab = [l for l in t.split('\n') if l.startswith('|')]; cap = [l for l in t.split('\n') if l.startswith('::')]
    rest = [l for l in t.split('\n') if not l.startswith(('|', '::'))]
    n = lambda x: len(re.findall(r"[\w'’.,%]+", ' '.join(x)))
    print(f.split('/')[-1], 'all', total, '| outside folds: text', n(rest), 'tables', n(tab), 'captions', n(cap))
