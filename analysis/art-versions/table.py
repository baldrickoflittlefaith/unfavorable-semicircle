"""List of the revisions and, where the text is held, which opening sentence it has.  python -I -B table.py RAWDIR > versions.tsv"""
import json, re, sys
raw = sys.argv[1]; L = json.load(open(raw + '/list.json')); T = json.load(open(raw + '/text.json')); names = {}
same = {r['sha1']: T[str(r['revid'])] for r in L if r.get('sha1') and str(r['revid']) in T}
print('revision\tfrom (UTC)\tbytes\topening sentence')
for r in L:
    t = T.get(str(r['revid'])) or same.get(r.get('sha1')); s = 'not read'  # a revision with the checksum of a text that is held has the same text
    if t:
        t = re.sub(r'<!--.*?-->', '', t, flags=re.S); t = re.sub(r'<ref[^>/]*/>|<ref.*?</ref>', '', t, flags=re.S)
        t = re.search(r"^'''Art'''.*$", t, re.M).group(0); t = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', t).replace("'''", '')
        s = re.match(r'.*?\.(?= |$)', t).group(0)
        if s not in names: names[s] = chr(65 + len(names)); print(names[s], '=', s, file=sys.stderr)
        s = names[s]
    print(r['revid'], r['timestamp'], r['size'], s, sep='\t')
