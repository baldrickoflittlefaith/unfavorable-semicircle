# usage: s.py < lines "service<TAB>query<TAB>result<TAB>use"
import sys,datetime,os
F='/path/to/unfavorable-semicircle/sources/web-finds/SEARCHES.tsv'
new=not os.path.exists(F)
with open(F,'a') as f:
    if new: f.write('date\tservice\texact_query_or_address\tresult\tuse\n')
    for l in sys.stdin:
        l=l.rstrip('\n')
        if not l.strip(): continue
        p=l.split('\t')
        assert len(p)==4,(len(p),l)
        f.write(datetime.date.today().isoformat()+'\t'+l+'\n')
