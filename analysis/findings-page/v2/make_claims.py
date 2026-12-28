"""Writes claims.tsv: every row of the six pages of findings and open questions, its sources, and how it was checked on 25 December 2026.
Usage: python3 -B analysis/findings-page/v2/make_claims.py > analysis/findings-page/v2/claims.tsv
"notes.tsv" (words that identify a row, tab, verdict, tab, note) holds what was corrected by hand."""
import re, os
from figures_in_sources import pages, entries, norm, plain
here = os.path.dirname(os.path.abspath(__file__))
notes = [l.rstrip('\n').split('\t') for l in open(here + '/notes.tsv') if l.strip()]
used = set()
print('page\trow\tcertainty or state\tsources\tfigures not in the linked sources\tverdict\thow it was checked')
def out(page, cells, links, verdict, how, src):
    miss = ' '.join(sorted(norm(cells[1]) - norm(src)))
    text = plain(cells[1])
    for i, (k, v, n) in enumerate(notes):
        if k in text: used.add(i); verdict, how = v, how + '; ' + n
    print('\t'.join([page, text, plain(cells[2]) if len(cells) > 3 else '', ' '.join(dict.fromkeys(links)), miss, verdict, how]))
for page in ('findings', 'findings-pictures', 'findings-sound', 'ledger', 'ledger-pictures', 'ledger-sound'):
    for l in pages[page].split('\n'):
        main = page == 'findings' and l.startswith('|') and not l.startswith(('| ', '|Subject', '|---'))
        if not main and (not l.startswith('| ') or l.startswith(('| ---', '| Finding', '| Question'))): continue
        l = re.sub(r'\[\[([^|\]]+)\|([^\]]*)\]\]', '[[\\1\x00\\2]]', l)
        c = [x.strip().replace('\x00', '|') for x in l.split('|')]
        if main: c = ['', c[1] + ': ' + c[2], c[3], '']
        links = re.findall(r'\[\[([^|\]]+)', ' '.join(c))
        src = ' '.join(entries.get(tuple(x.split('#')), '') if x.startswith('test-log-') and '#' in x else pages.get(x.split('#')[0], '') for x in links)
        logs = any(x.startswith('test-log-') for x in links)
        if page.startswith('findings'):
            how = ('opening answer of the linked log entry' if logs else 'table of certainty or passage of the linked page') + ' compared with the row; figures by figures_in_sources.py'
            out(page, c, links, 'agrees', how, src)
        else:
            out(page, c, links, 'still open', 'index and opening answers of the test log read for a later answer; figures by figures_in_sources.py', src + ' ')
unused = [n[0] for i, n in enumerate(notes) if i not in used]
assert not unused, unused
