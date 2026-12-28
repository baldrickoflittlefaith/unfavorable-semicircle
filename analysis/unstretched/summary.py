"""summary.py HITS.tsv : reads what search.py wrote."""
import sys,collections; R=[l.rstrip('\n').split('\t') for l in open(sys.argv[1])]; T=collections.defaultdict(list); files=set()
for r in R:
    if r[1]=='empty': continue
    files.add(r[0]); f=r[-1].split('/')[-1][:40]; q,at=r[3].rsplit('@',1); q=q.split('-LL')[0]; q='neo' if q.startswith('neo') else q
    if r[2]=='wave':
        for k,m in ((4,'as it is'),(7,'clipped')): T[('wave, '+m,q)].append((float(r[k]),at,f,r[1],r[k+1],'',float(r[k+2])))
    else:
        for k,m in ((4,'pitch follows'),(9,'pitch kept')): T[('shape, '+m,q)].append((float(r[k]),at,f,r[1],r[k+1],'x'+r[k+2],float(r[k+3])))
print(len(files),'soundtracks with sound')
OWN={'neo':['NEO'],'form0':['FORM'],'form1':['FORM'],'form2':['FORM']}
for (m,q),v in sorted(T.items()):
    own=OWN.get(q,[]); a=[x for x in v if not any(o in x[2] for o in own)]; b=[x for x in v if any(o in x[2] for o in own)]; a.sort(reverse=True); rv=sorted(((x[6],x[1],x[2]) for x in a),reverse=True)
    print('%s | %s | %d tries | best: %s | reversed best: %s | 0.8 or more: %d%s'%(m,q,len(a),'; '.join('%.3f %s s in %s %s at %s %s'%x[:6] for x in a[:4]),'; '.join('%.3f %s s in %s'%x for x in rv[:2]),sum(x[0]>=.8 for x in a),(' | in its own video(s): %.3f'%max(x[0] for x in b)) if b else ''))
