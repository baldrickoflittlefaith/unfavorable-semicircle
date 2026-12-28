import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
for s,v in by.items():
    m=C.Counter(r['audio_md5'] for r in v); lab={}
    for r in v: lab.setdefault(r['audio_md5'],r['char'][:16])
    e=len(v)/len(m); x=sum((c-e)**2/e for c in m.values()); d=len(m)-1
    print(s,len(v),'distinct audio',len(m),'chi2/dof',round(x/max(d,1),2),'z',round((x-d)/max(1,(2*d))**.5,2), [(lab[k],c) for k,c in m.most_common(22 if s in(12,15,20,26) else 4)], 'min',min(m.values()))
