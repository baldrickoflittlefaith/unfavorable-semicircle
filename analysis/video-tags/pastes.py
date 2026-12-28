"""Turns the two lists of tags of 13 September 2017 (saved pastebin pages) into tags-2017.tsv and counts them.

  python3 -I pastes.py mkieDTyb.html PfgLxz3m.html
"""
import ast
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
rows = {}
for p, channel in zip(sys.argv[1:], ('second channel', 'Stabilitory Newing')):
    s = open(p, encoding='utf8', errors='replace').read()
    for x in re.findall(r'<div class="(?:de\d|li1|li2)">(.*?)</div>', s, re.S):
        x = html.unescape(re.sub(r'<[^>]+>', '', x)).strip()
        if x.startswith('['):
            title, tags, address, when = ast.literal_eval(x)
            rows[address[-11:]] = (channel, when, title, address[-11:], ' | '.join(tags))
rows = sorted(rows.values())
with open(os.path.join(HERE, 'tags-2017.tsv'), 'w') as f:
    f.write('channel\tposted_utc\ttitle\tyoutube_id\ttags\n')
    f.writelines('\t'.join(r) + '\n' for r in rows)
for c in ('second channel', 'Stabilitory Newing'):
    v = [r for r in rows if r[0] == c]
    tagged = [r for r in v if r[4]]
    print(f'{c}: {len(v)} videos, {len(tagged)} with tags, {len(v) - len(tagged)} without')
    if tagged:
        same = [r for r in tagged if r[4] == r[2]]
        print(f'  tag is the exact title: {len(same)}, {same[0][2]} to {same[-1][2]}, {same[0][1]} to {same[-1][1]}')
        for r in tagged:
            if r not in same:
                print('  other:', r[2], r[1], r[4])
        print('  first without tags:', *next(r for r in v if not r[4])[1:3])
