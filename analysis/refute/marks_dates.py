"""File birth times: was the CHECKS file of a folder made at least 60 s before the first result file there? (statx birth time, this machine only)"""
import os,glob,subprocess
from collections import Counter
c=Counter()
for p in sorted(glob.glob('analysis/**/*CHECKS*',recursive=True)):
    if 'garble' in p or 'refute' in p: continue
    d=os.path.dirname(p); f=[q for q in glob.glob(d+'/*') if os.path.isfile(q) and 'CHECKS' not in q]
    r=[q for q in f if q.endswith(('.txt','.tsv','.png','.csv','.log')) and 'commands' not in q]
    if not r: c['no result']+=1; continue
    b=lambda q:float(subprocess.run(['stat','-c','%.W',q],capture_output=True,text=True).stdout)
    k=min(b(q) for q in r)-b(p)
    c['marks 60 s or more earlier' if k>=60 else 'within 60 s of each other' if k>-60 else 'marks file made later']+=1
    c['marks file changed after its making by 60 s or more']+= os.path.getmtime(p)-b(p)>=60
print(dict(c))
