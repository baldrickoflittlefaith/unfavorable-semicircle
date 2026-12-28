"""python3 -I steps.py ALL.tsv ../videos.csv : which fields change where. ALL.tsv from fields.py, in the order of videos.csv"""
import csv,sys,collections,re
from datetime import datetime,timezone
V=list(csv.DictReader(open(sys.argv[2],encoding='utf-8'))); A=list(csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t')); assert [v['path'] for v in V]==[a['path'] for a in A]
B=sorted(((int(v['number']),a,v) for v,a in zip(V,A) if v['series']=='brill'),key=lambda x:x[0]); print('BRILL files',len(B),'errors',sum(a['note']!='' for _,a,_ in B))
J=lambda a:'joined with ffmpeg' if 'SoundHandler' in a['aname'] else 'YouTube MP4' if 'Google' in a['aname'] else '?'
for s,q in (('up to 21001',lambda n:n<21002),('from 21002',lambda n:n>21001)):
    S=[a for n,a,_ in B if q(n)]; print('\n==',s,len(S)); 
    for k in A[0]:
        if k in('path',): continue
        c=collections.Counter(a[k] for a in S)
        if len(c)<=8: print(' ',k,dict(c.most_common()))
        else:
            try: x=sorted(float(a[k]) for a in S if a[k]!=''); print('  %s: %d values, least %g, 1%% %g, middle %g, 99%% %g, most %g'%(k,len(c),x[0],x[len(x)//100],x[len(x)//2],x[-len(x)//100],x[-1]))
            except ValueError: print(' ',k,len(c),'values',c.most_common(4))
B=[b for b in B if b[1]['note']=='']; print('\nwhere a field with few values changes along the number, MP4 files only (first 6 places)')
for k in A[0]:
    c=collections.Counter(a[k] for _,a,_ in B)
    if k in('path','qp') or len(c)<2 or len(c)>60: continue
    p=[(n,B[i-1][1][k][:40],a[k][:40]) for i,(n,a,_) in enumerate(B) if i and a[k]!=B[i-1][1][k]]; print(' ',k,len(p),'changes',p[:6])
R=sorted((float(v['time_utc_epoch']),v['title'],J(a)) for v,a in zip(V,A) if a['note']==''); f=lambda t:datetime.fromtimestamp(t,timezone.utc).strftime('%F %T'); print('\nall first-channel MP4 files in order of time: where the way they were saved changes')
for p,q in zip(R,R[1:]):
    if p[2]!=q[2]: print(' ',p[2],'to',f(p[0]),p[1],'| then',q[2],'from',f(q[0]),q[1])
print('  YouTube MP4 (format 18):',sum(r[2]=='YouTube MP4' for r in R))
print('\nfirst channel by series and season: how each file was saved')
D=collections.OrderedDict()
for v,a in zip(V,A): D.setdefault((v['series'],v['season']),[]).append((v,a))
for k,l in D.items():
    c=collections.Counter((J(a),a['prof'],a['level'],'%s fps'%round(float(a['vn'] or 0)/float(a['vdur'] or 1)) if a['vdur'] not in('','0.0') else '',(a['akbps'].split('.')[0]+' kbit/s '+{'1208':'mono','1210':'stereo'}.get(a['aasc'][:4],'')),a['tags'].split('=')[-1] if 'Lavf' in a['tags'] else 'gstd') for _,a in l); print(k,len(l),c.most_common(7))
