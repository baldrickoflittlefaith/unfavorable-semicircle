r"""python3 -I times.py ALL.tsv ../videos.csv MKV.txt : when the files were made, against the upload times, and the pauses. MKV.txt: ffprobe lines of the files that are not MP4"""
import csv,re,sys,datetime as D,collections,statistics as st
A={r['path']:r for r in csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t')}; V={r['path']:r for r in csv.DictReader(open(sys.argv[2],encoding='utf-8'))}
name={p.split('/')[-1]:p for p in V}; f=lambda t:D.datetime.fromtimestamp(t,D.timezone.utc).strftime('%F %T'); L=[]
for l in open(sys.argv[3],encoding='utf-8'):
    n=l.split('|')[0]; m=re.search(r'CREATION_TIME=([\d-]+ [\d:]+)',l); v=V[name[n]]
    if not m: print('no picture time:',n[:14]+n[-10:],re.findall(r'codec_name=\w+',l)); continue
    c=D.datetime.strptime(m[1],'%Y-%m-%d %H:%M:%S').replace(tzinfo=D.timezone.utc).timestamp(); L.append((float(v['time_utc_epoch']),round(c-float(v['time_utc_epoch'])),v['series'],v['number'],'/'.join(re.findall(r'codec_name=(\w+)',l))))
L.sort(); print('MKV files with a picture time:',collections.Counter((x[2],x[4]) for x in L)); q=[x for x in L if x[2]=='brill']; print('BRILL MKV: Main picture made this many seconds after the file time:',sorted(collections.Counter(x[1] for x in q).items()))
print('  first and last:',q[0],f(q[0][0]),q[-1],f(q[-1][0])); print('  others:',[x for x in L if x[2]!='brill'])
c=collections.Counter(int(a['created'])-2082844800-round(float(V[p]['time_utc_epoch'])) for p,a in A.items() if 'Google' in a['aname'] and V[p]['series']=='brill'); print('format 18, made minus file time, s:',sorted(c.items())[:12])
B=sorted((int(v['number']),float(v['time_utc_epoch'])) for v in V.values() if v['series']=='brill'); g=[(n,t,t-B[i-1][1]) for i,(n,t) in enumerate(B) if i and n-B[i-1][0]==1]; G={n:d for n,_,d in g}
for n,t in B:
    if 20992<=n<=21012: print(n,f(t),'gap',G.get(n,'number missing before'))
for a,b in ((19002,21001),(21002,21002),(21003,23002)): z=sorted(x[2] for x in g if a<=x[0]<=b); print('gaps %d to %d: middle %g, 5%% %g, 95%% %g'%(a,b,z[len(z)//2],z[len(z)//20],z[len(z)*19//20]))
print('pauses over 5 min (number after the pause):',[(n,f(t),'%d min'%round(d/60)) for n,t,d in g if d>300])
