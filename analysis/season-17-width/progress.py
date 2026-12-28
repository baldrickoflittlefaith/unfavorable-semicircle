"""progress.py [MINUTES] : runs done, speed over the last MINUTES (from the times of the stored layouts), time left. Shows no score"""
import glob,os,sys,time
m=float(sys.argv[1]) if len(sys.argv)>1 else 20; H='analysis/season-17-width'; q=[l.strip() for l in open('work/season-17-width/queue.txt')]; d=set()
for f in glob.glob(H+'/runs-2*.tsv'): d|={':'.join(l.split('\t')[:2]) for l in open(f) if not l.startswith('list')}
t=[os.path.getmtime(f) for f in glob.glob('work/season-17-width/all/*.npz')]; r=sum(v>time.time()-60*m for v in t)/m; ok=lambda s:'@' not in s and int(s.split(':')[1])%4==0; w=lambda s:int(s.split(':')[1]); K=lambda s:s.startswith('t') and s[1].isdigit()
a=[s for s in q if not K(s) and ok(s) and (w(s)-60)%8==0]; b=[s for s in q if not K(s) and ok(s)]; print(time.strftime('%H:%M'),f'{len(d)} runs done, {r:.2f} a minute')
for n,s in (('provisional verdict (13 widths)',a),('verdict (26 widths)',b),('everything',q)): L=sum(x not in d for x in s); print(f'  {n}: {L} left'+(f', {L/r/60:.1f} h, at '+time.strftime('%a %H:%M',time.localtime(time.time()+60*L/r)) if r else ''))
