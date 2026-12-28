"""Judges elsewhere.tsv by the marks of 1b in CHECKS.txt.   python -B elsewhere_judge.py > elsewhere.txt"""
import csv,collections
R=[r for r in csv.DictReader(open(__file__.replace('_judge.py', '.tsv')),delimiter='\t') if r['likeness']]; bk=collections.defaultdict(float); ot=collections.defaultdict(float)
for r in R:
    v=float(r['likeness'])
    if r['kind']=='other': ot[r['sample']]=max(ot[r['sample']],v)
    elif r['direction']=='backwards': bk[r['sample']]=max(bk[r['sample']],v)
print('backwards',dict(bk)); print('other',dict(ot)); c=collections.defaultdict(list); top=collections.defaultdict(float)
for r in R:
    if r['kind']!='channel' or r['direction']!='forwards': continue
    v=float(r['likeness']); top[r['soundtrack']]=max(top[r['soundtrack']],v)
    if v>1.25*max(bk[r['sample']],ot[r['sample']]): c[r['soundtrack'],r['sample']].append((v,r['side'],r['start'],float(r['semitones'])))
for k,v in sorted(c.items()): print(k,len(v),sorted(v,reverse=True)[:3], collections.Counter(round(x[3],1) for x in v).most_common(6))
print(dict(top))
