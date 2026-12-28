"""python3 -B extra.py FRAMES.pkl PROJECT > extra.txt : three leftovers. DEPTH's dots from the joined copy (50 x 50 picture centred in 128 x 128); whether counts of 0 to 5 dots are even
in the disputed videos; and dots per picture for the figure (series.tsv). A picture = a run of frames with the same background and strong dots."""
import sys,pickle,subprocess,glob,numpy as np
exec(open('measure.py').read().split('G=C.OrderedDict()')[0]); P=sys.argv[2]
f=[x for x in glob.glob(P+'/one-offs/twitter/depth-joined/*') if 'full' in x][0]; A=[]
for t in np.linspace(60,15000,60):
    b=subprocess.run(['ffmpeg','-v','error','-nostdin','-threads','1','-ss',str(t),'-i','file:'+f,'-an','-frames:v','1','-pix_fmt','yuv444p','-f','rawvideo','-'],capture_output=True).stdout
    if len(b)==3*128*128: A.append(np.frombuffer(b,np.uint8).reshape(3,128,128)[:,39:89,39:89])
def pics(F):
    Y,b,d,m,col,flat=dots(F); st=m&(abs(d)>STR); last=None
    for k in range(len(F)):
        now=(tuple(b[k].round()),tuple(np.flatnonzero(st[k])))
        if now!=last: yield Y[k],int(st[k].sum()),int(m[k].sum()),float((d[k][st[k]]<0).sum())
        last=now
q=list(pics(np.array(A))); n=np.array([x[2] for x in q]); print('DEPTH, joined copy:',len(A),'frames, dots each mean',n.mean().round(2),'counts 0,1,2...',np.bincount(n),'strong',np.mean([x[1] for x in q]).round(2),'dark share by background under 60, 60 to 200, over:',[round(sum(x[3] for x in q if lo<=x[0]<hi)/max(1,sum(x[1] for x in q if lo<=x[0]<hi)),2) for lo,hi in((0,60),(60,200),(200,256))])
g=np.random.default_rng(1); out=[]
for s in ('FMI','SECOND (re-upload)','STRAND (re-upload)','REVI','PORT','RUN','CFO','FORM'):
    h=np.zeros(12,int)
    for r in R:
        if r['series']==s:
            for k,t,F in r['parts']:
                if k!='key' and len(F):
                    for Y,a,b,c in pics(F):
                        if Y<60: h[min(a,11)]+=1
    o=h[:6]; e=o.sum()/6; x=((o-e)**2/e).sum(); sim=g.multinomial(o.sum(),[1/6]*6,20000); p=np.mean(((sim-e)**2/e).sum(1)>=x); print(f'{s:22s} pictures with 0 to 5 dots {o}, more than 5: {h[6:].sum()}; chance of being this uneven if each of 0 to 5 is equally likely: {p:.3f}')
D=dict(l.rstrip('\n').split('\t') for l in open('dates.tsv')); G={}
for r in R: G.setdefault((r['channel'],r['series'],r['kind']),[]).append(r)
w=open('series.tsv','w'); w.write('date\tchannel\tseries\tpictures\tmean\tlow\thigh\tdark_share\n')
for (c,s,k),L in G.items():
    v=[x for r in L for kk,t,F in r['parts'] if kk!='key' and len(F) for x in pics(F)]; one=c=='first' and (s.startswith('season') or s=='LOCK')
    if one: v=[x for x in v if x[0]>=60]
    if not v: continue
    n=np.array([x[1] for x in v]); w.write(f"{D.get(s)}\t{c}\t{s}\t{len(n)}\t{n.mean():.2f}\t{np.percentile(n,10):.0f}\t{np.percentile(n,90):.0f}\t{sum(x[3] for x in v)/max(1,n.sum()):.2f}\n")
import csv,gzip,collections as C   # season 1: videos with one colour and one dot place. Are they the same file?
z=np.load(P+'/analysis/layout/tab.npz',allow_pickle=True); V=list(csv.DictReader(gzip.open(P+'/analysis/hunt/kept/videos-first-version.csv.gz','rt',encoding='utf-8'))); K=C.defaultdict(list)
for i in np.flatnonzero((z['season']==1)&(z['depth']>12)): K[(*np.rint([z['y'][i],z['u'][i],z['v'][i]]).astype(int),z['dx'][i],z['dy'][i])].append(i)
for v in K.values():
    if len(v)>1: print('season 1, same colour and dot place:',[(V[i]['title'],V[i]['time_utc_epoch'],subprocess.run(['ffmpeg','-v','error','-nostdin','-i','file:'+V[i]['path'],'-an','-f','md5','-'],capture_output=True,text=True).stdout.strip()[4:12]) for i in v])
