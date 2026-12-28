# The grid test on every different soundtrack.   python3 -I survey.py PART PARTS > part.tsv     (after inventory.py and the comparison sounds)
import os,sys,re,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, lib
from lib import B
P=os.path.realpath(lib.H+'/../..')+'/'; part,parts=int(sys.argv[1]),int(sys.argv[2])
R=[l.rstrip('\n').split('\t') for l in open(lib.H+'/inventory.tsv') if not l.startswith('#')][1:]
R=[r for r in R if r[4]!='none' and len(r)==10 and r[9]]
webm={os.path.splitext(os.path.basename(r[1]))[0] for r in R if r[1].endswith('.webm')}
R=[r for r in R if not(r[1].endswith('.mp4') and os.path.splitext(os.path.basename(r[1]))[0] in webm)]      # the same video in two formats: WebM
T={}
for r in R: T.setdefault(r[9],[r,0]); T[r[9]][1]+=1
STEP={44100:B*147,48000:B*160}; G=1000; N=(G+6)*B
def stream(f,rate):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-map','0:a:0','-ac','2','-f','f32le','-'],stdout=subprocess.PIPE); n=B*8*500
    while True:
        b=p.stdout.read(n)
        if not b: break
        yield np.frombuffer(b[:len(b)//8*8],'<f4').reshape(-1,2)
    p.wait()
def regions(f,rate):                                # first pass: which 576-blocks hold sound; then up to two stretches, starts on whole STEPs
    L=[]
    for x in stream(f,rate):
        q=x[:len(x)//B*B].reshape(-1,B*2); L.append(np.ptp(q,axis=1)>=.002)
    L=np.concatenate(L).astype(int); W=min(len(L),G+6); c=np.r_[0,np.cumsum(L)]; st=np.arange(0,max(1,len(L)-W+1),STEP[rate]//B); s=c[np.minimum(st+W,len(L))]-c[st]
    a=np.flatnonzero(s==s.max()); a=st[a[len(a)//2]]; out=[(a,s.max()/W)]; far=np.abs(st-a)>=W
    if far.any() and s[far].max()>=300: k=np.flatnonzero(far&(s==s[far].max())); k=st[k[len(k)//2]]; out.append((k,(c[min(k+W,len(L))]-c[k])/W))
    elif len(L)<2*W and len(L)>=600:                 # a short sound: its two halves
        out.append((-1,0))
    return out,len(L),L.sum()
def cut(f,rate,starts):                              # second pass, decoded from the start so that the place is exact
    got={s:[] for s in starts}; o=0; last=max(starts)*B+N
    for x in stream(f,rate):
        for s in starts:
            a,b=max(s*B,o),min(s*B+N,o+len(x))
            if b>a: got[s].append(x[a-o:b-o])
        o+=len(x)
        if o>=last: pass
    return {s:np.concatenate(v) for s,v in got.items()}
def to(x,a,b): 
    return x if a==b else np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(a),'-ac','2','-i','-','-ar',str(b),'-f','f32le','-'],input=x.tobytes(),capture_output=True).stdout,'<f4').reshape(-1,2)
def one(x,rate):
    out=[]
    for r in (44100,48000):
        y=to(x,rate,r)
        for side,v in lib.views(y).items():
            if len(v)<B*20 or np.abs(v).max()<1e-4: continue
            z,k,_=lib.grid(v,G)
            if z==z: out.append((float(z),k,r,side))
    return (max(out) if out else None),out
if __name__=='__main__':
    for i,(h,(r,n)) in enumerate(sorted(T.items(),key=lambda t:-float(t[1][0][7] or 0))):
        if i%parts!=part: continue
        f=P+r[1]; rate=int(r[5]); reg,blocks,loud=regions(f,rate); half=len(reg)==2 and reg[1][0]==-1
        c=cut(f,rate,[s for s,_ in reg if s>=0]); x=c[reg[0][0]]
        b,al=one(x,rate); tre=max((lib.treble(v,rate) for v in lib.views(x).values())) if len(x) else -99
        if half: m=(len(x)//2)//STEP[rate]*STEP[rate]; m=m or STEP[rate]; b2=one(x[:m],rate)[0]; b3=one(x[m:],rate)[0]; b2=b2 if b and b2 and b2[1]==b[1] else (min(b2,b3) if b2 and b3 else None)
        else: b2=one(c[reg[1][0]],rate)[0] if len(reg)==2 else None
        s=lambda q:'-\t-\t-\t-' if q is None else '%.1f\t%d\t%d\t%s'%q
        print(r[0],r[1],max(n,int(r[2] or 0)),r[3],r[4],rate,r[6],'%.1f'%float(r[7]),'%.0f'%(loud*B/rate),'%.0f'%(reg[0][0]*B/rate),'%.2f'%reg[0][1],'%.1f'%tre,s(b),s(b2),' '.join('%.1f@%d/%d%s'%(o[0],o[1],o[2]//100,o[3]) for o in al),h,sep='\t',flush=True)
