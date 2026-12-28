"""Counts the video addresses looked up in the Wayback Machine and lists them in lookups.tsv.

  python3 -I lookups.py CDXFOLDER        from the project folder; CDXFOLDER is the one that fetch.py filled
"""
import collections
import csv
import glob
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
first = {r['youtube_id']: r['title'] for r in csv.DictReader(open('analysis/videos.csv'))}
later = {r['youtube_id']: r for r in csv.DictReader(open(os.path.join(HERE, 'tags-2017.tsv')), delimiter='\t')}
rows, count = [], collections.Counter()
for p in sorted(glob.glob(os.path.join(sys.argv[1], '*.cdx'))):
    i = os.path.basename(p)[:-4]
    who = 'first channel' if i in first else later[i]['channel'] if i in later else 'not in the lists'
    title = first.get(i) or (later[i]['title'] if i in later else '')
    caps = [l.split() for l in open(p) if l.strip()]
    pages = [c[0] for c in caps if c[2] == '200']
    rows.append((who, i, title, str(len(caps)), ' '.join(pages)))
    count[who, 'looked up'] += 1
    count[who, 'with any capture'] += bool(caps)
    count[who, 'with a saved page'] += bool(pages)
with open(os.path.join(HERE, 'lookups.tsv'), 'w') as f:
    f.write('channel\tyoutube_id\ttitle\tcaptures_2015_to_2017\tsaved_pages\n')
    f.writelines('\t'.join(r) + '\n' for r in sorted(rows))
for k, v in sorted(count.items()):
    print(*k, v, sep='\t')
