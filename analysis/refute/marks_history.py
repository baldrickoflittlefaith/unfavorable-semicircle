"""For every CHECKS file: was it committed before the results of its folder? Uses git history only."""
import subprocess,collections,os
out=subprocess.run(['git','log','--reverse','--name-status','--no-renames','--format=@%H %ct'],capture_output=True,text=True).stdout
first={};n={};t=0
for l in out.split('\n'):
    if l.startswith('@'): h,t=l[1:].split(); t=int(t)
    elif '\t' in l:
        s,p=l.split('\t',1)
        first.setdefault(p,(t,h)); n[p]=n.get(p,0)+1
chk=[p for p in first if p.startswith('analysis/') and 'CHECKS' in os.path.basename(p) and 'garble' not in p and 'refute' not in p]
same=before=after=alone=0; ex=[]; once=0
for p in chk:
    d=os.path.dirname(p)+'/'
    res=[q for q in first if q.startswith(d) and q!=p and 'CHECKS' not in q and q.endswith(('.txt','.tsv','.png','.csv','.log'))]
    once+= n[p]==1
    if not res: alone+=1; continue
    m=min(first[q][0] for q in res)
    if first[p][0]<m: before+=1; ex.append((p,m-first[p][0]))
    elif first[p][0]==m: same+=1
    else: after+=1
print('CHECKS files in history',len(chk),'| committed before any result of the folder',before,'| in the same commit',same,'| after',after,'| no result file',alone,'| committed only once',once)
for e in ex: print('  before by s:',e)
