"""python3 -B survey.py PROJECT OUT.npz : samples frames of every series and one-off, and saves the frames (brightness and two colour planes). Marks are in CHECKS.txt"""
import sys,os,re,glob,csv,json,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
P,O=sys.argv[1:3]; g=np.random.default_rng(1); e=glob.escape; AR=P+'/archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/'
def probe(f):
    d=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate:format=duration','-of','json','file:'+f],capture_output=True,text=True).stdout)
    s=d['streams'][0]; a,b=s['r_frame_rate'].split('/'); return s['width'],s['height'],int(a)/int(b),float(d['format']['duration'])
def raw(f,w,h,pre=(),n=None,key=False):
    c=['ffmpeg','-v','error','-nostdin','-threads','1',*(['-skip_frame','nokey'] if key else []),*pre,'-i','file:'+f,'-an',*(['-frames:v',str(n)] if n else []),'-fps_mode','passthrough','-pix_fmt','yuv444p','-sws_flags','neighbor','-f','rawvideo','-']
    b=subprocess.run(c,capture_output=True).stdout; k=len(b)//(3*w*h); return np.frombuffer(b[:k*3*w*h],np.uint8).reshape(k,3,h,w)
S=[] # (channel, series, kind, files)
sea={}
for r in csv.DictReader(open(P+'/analysis/videos.csv')): sea.setdefault('BRILL' if r['series']=='brill' else 'season %02d'%int(r['season']),[]).append(r['path'])
for k in sorted(sea): S.append(('first',k,'short',sea[k]))
G=lambda q:sorted(glob.glob(q))
Y2=P+'/archive-org/unfavorablesemicircle_201912/youtube2/'
S.append(('second','BRILL 50000s','short',G(e(Y2)+'♐ BRILL 5*')))
for d in ('April 10','CAB','EL','LEE','MUL','NIL','POINT','RIA'): S.append(('twitter1',d,'short',[f for x in G(e(AR)+f'Twitter/{d}*') for f in G(e(x)+'/*.mp4')]))
S.append(('first','OR','long',G(e(AR)+'First Youtube/OR series/*')))
num=lambda f:int(re.search(r'(\d+)',os.path.basename(f)).group(1))
def spread(F): F=sorted(F,key=num); return [F[i] for i in sorted({round(x) for x in np.linspace(0,len(F)-1,min(4,len(F)))})]
for n in 'SLIM FEND FOND BROTHER LOCUS CLEAN BREADTH MOTH DUAL BROAD'.split(): S.append(('second',n,'long',spread([f for f in glob.glob(e(Y2)+'*'+n+' *.webm')])))
S.append(('second','numbered','long',spread([f for f in glob.glob(e(Y2)+'[0-9]*.webm')]))); S.append(('second','BRINE','long',spread(glob.glob(e(P)+'/brine/*.webm'))))
one=lambda f:re.sub(r'(-[\w-]{11})?\.\w+$','',os.path.basename(f)).replace('♐','').strip() or 'nameless'
for d,c in (('first-channel','first'),('second-channel','second'),('ot-channel','OT'),('stabilitory-newing','SN')):
    seen=set()
    for f in G(P+f'/one-offs/{d}/*'):
        if f.endswith('lWOQ1qEzM0c.mp4'): continue   # LIMIT's mp4 has only 100 frames
        if f.endswith(('.mp4','.mkv','.webm')) and one(f)+('' if 'BRILL 49999' not in f else f[-8:]) not in seen: seen.add(one(f)+('' if 'BRILL 49999' not in f else f[-8:])); S.append((c,one(f)+(' (short)' if 'T52oX' in f else ''),'long',[f]))
S.append(('SN','+BELT','long',spread(glob.glob(e(P)+'/stabilitory-newing-BELT/*.mp4')))); S.append(('SN','+BROTHER','long',spread(glob.glob(e(P)+'/stabilitory-newing-BROTHER/*.webm'))))
for f in G(e(AR)+'Third YouTube/*.*'):
    if f.endswith(('.mp4','.webm')): S.append(('third',one(f),'long',[f]))
S.append(('third','AZO','long',G(e(AR)+'Third YouTube/AZO series/*'))); S.append(('third','FORM','long',G(e(AR)+'Third YouTube/FORM series/*')))
S.append(('twitter1','574016','long',[AR+'Twitter/♐574016.mp4']))
S+= [('twitter2','DDR_DONE','long',[AR+'Twitter/♐DDR_DONE.mp4']),('twitter2','REVI','long',[AR+'Twitter/♐REVI.mp4']),('twitter2','FMI','long',spread(glob.glob(e(AR)+'Twitter/FMI series/*.mp4')))]
R=P+'/sources/web-finds/youtube-reuploads/'
S+= [('twitter2','SECOND (re-upload)','long',[R+x+'.mp4' for x in ('r9Fsa2TjMXA','ti-dVW442Q4')]),('twitter2','STRAND (re-upload)','long',[R+'_rWvYAIGyHo.mp4'])]
S+= [('imitation','BERING','long',G(e(Y2)+'*BERING*'))]
ODD=set()
for c,s,k,F in S:
    if k=='short' and F and any(probe(F[i])[:2]!=(50,50) for i in (0,len(F)//2,-1)): ODD.add(s)
print('short series not 50 x 50:',ODD,flush=True)
def sample(j):
    c,s,k,f=j; w,h,r,T=(50,50,0,5) if k=='short' and s not in ODD else probe(f); out=[]
    if k=='short':
        a=raw(f,w,h); assert len(a); out.append(('mean',0,np.rint(a.mean(0))[None].astype(np.uint8)))
    else:
        if T<20: out.append(('run',0,raw(f,w,h)[:480]))
        else:
            for t in np.linspace(.02,.98,12)*T: out.append(('run',t,raw(f,w,h,('-ss','%.2f'%t),40)))
            for t in np.linspace(.02,.98,12)*T: out.append(('key',t,raw(f,w,h,('-ss','%.2f'%t,'-noaccurate_seek'),1,True)))
    return dict(channel=c,series=s,kind=k,file=os.path.relpath(f,P) if f.startswith(P) else os.path.basename(f),w=w,h=h,rate=r,seconds=T,parts=out)
if len(sys.argv)>3: S=[x for x in S if x[1]==sys.argv[3]]   # one series only
J=[(c,s,k,f) for c,s,k,F in S for f in ([F[i] for i in np.sort(g.choice(len(F),min(100,len(F)),replace=False))] if k=='short' else F)]
print(len(S),'series,',len(J),'files; empty:',[s[1] for s in S if not s[3]],flush=True)
def safe(j):
    try: return sample(j)
    except Exception as x: print('FAILED',j[1],os.path.basename(j[3]),x,flush=True)
with ThreadPoolExecutor(2) as p: res=[x for x in p.map(safe,J) if x]
import pickle; pickle.dump(res,open(O,'wb')); print('saved',len(res))
