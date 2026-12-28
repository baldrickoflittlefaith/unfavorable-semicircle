"""frame_slide.py : the rules of CHECKS.txt applied to finished layouts; writes result.tsv and slides.npz. From the project folder; S4_ALL: folder with the layouts of straighten4"""
import glob,os,re,sys,numpy as np
F='analysis/season-17-width/frame-slide/'; A=os.environ['S4_ALL']+'/'
src=open('analysis/straighten4/lib4.py').read(); BLUR=np.exp(-.5*(np.arange(-12,13)/4.)**2); exec(src[src.index('def shape'):src.index('def one4')])
def frame(x,p,W):
    j=np.flatnonzero(np.diff(p)==1)+1; d=abs(x[j]-x[j-1]).sum(1); c=p[j]%W; r=p[j]//W; h=(p.max()//W+1)/2
    def J(m): n=np.bincount(c[m],minlength=W); s=np.bincount(c[m],d[m],minlength=W); return np.where(n>=3,s/np.maximum(n,1),np.nan)
    a=J(d>=0); s=int(np.nanargmax(a)); t=int(np.nanargmax(J(r<h))); b=int(np.nanargmax(J(r>=h))); far=lambda u:min((u-s)%W,(s-u)%W)
    return s,float((np.nanmax(a)-np.nanmean(a))/np.nanstd(a)),far(t),far(b)
def costs(x,p,W,seen,row):
    """cost of each move s for a break at the start of the row"""
    b=row*W; up=seen&(p<b)&(p>=b-8*W); dn=np.flatnonzero(seen&(p>=b)&(p<b+6*W)); n=b+60; B=np.zeros((n,3)); w=np.zeros(n); B[p[up]]=x[up]; w[p[up]]=1
    B=np.stack([np.convolve(B[:,k],BLUR,'same') for k in range(3)],1); Z=np.convolve(w,BLUR,'same'); ok=Z>BLUR.sum()/8; B=B/np.maximum(Z,1e-9)[:,None]; s=np.arange(W); q=p[dn][:,None]+s; t=np.zeros(W); m=np.zeros(W)
    for k in range(1,9):
        a=q-k*W; g=(a>=0)&(a<b); g&=ok[np.clip(a,0,n-1)]; d=abs(x[dn][:,None,:]-B[np.clip(a,0,n-1)]).sum(2); t+=(d*g).sum(0); m+=g.sum(0)
    return np.where(m>=.3*m.max(),t/np.maximum(m,1),np.nan),len(dn)
def slides(x,p,W,seen):
    p=p.copy(); out=[]
    for _ in range(3):
        best=(.1,)
        for row in range(6,p.max()//W+1-6):
            c,n=costs(x,p,W,seen,row)
            if n<60 or np.isnan(c[0]) or c[0]<=0: continue
            s=int(np.nanargmin(c)); f=1-c[s]/c[0]
            if f>best[0]: best=(f,row,s)
        if len(best)==1: break
        f,row,s=best; p[p>=row*W]+=s; out.append((row,s,round(float(f),3)))
    return p,out
if __name__=='__main__':
    J=[]; B={}
    for f in glob.glob('analysis/season-17-width/runs-2*.tsv'):
        for l in open(f):
            v=l.split('\t')
            if v[0]!='list' and '@' not in v[0] and int(v[1])%4==0 and v[0].split('-')[0] in ('true','turned','pieces','moved'): B[v[0]]=max(B.get(v[0],(-9,0)),(float(v[2]),int(v[1])))
    J+=[('17',n,W,f'work/season-17-width/all/{n}-{W}.npz') for n,(_,W) in B.items()]
    for S,W in (('4',92),('5',100)):
        for f in glob.glob(f'{A}{S}-{W}-*-0.npz'): m=re.match(r'\d+-\d+-(\w+)-(\d+)-',os.path.basename(f)); J.append((S,m[1] if m[1]=='true' else f'{m[1]}-{m[2]}',W,f))
    R=[]; P={}
    for S,n,W,f in J:
        z=np.load(f); x=z['x'].astype(float); p=z['pos'].astype(int); p=p-p[0]; hid=z['hid']; fr=frame(x,p,W); q,sl=slides(x,p,W,~hid); a,b=shape(x,p,W,hid),shape(x,q,W,hid); R.append((S,n,W,*fr,a,b,sl)); P[f'{S}|{n}']=q
        print(S,n,W,fr,round(a,3),round(b,3),sl,flush=True)
    np.savez_compressed(F+'slides.npz',**P)
    with open(F+'result.tsv','w') as o:
        o.write('season\tlist\twidth\tseam\tstrength\ttop_off\tbottom_off\tshapes_before\tshapes_after\tslides\n'); [o.write('\t'.join(f'{v:.4f}' if isinstance(v,float) else str(v) for v in r)+'\n') for r in R]
    print()
    for S in ('17','4','5'):
        t=[r for r in R if r[0]==S and r[1]=='true'][0]; c=[r for r in R if r[0]==S and r[1]!='true']; g=[r[8]-r[7] for r in c]; assert len(c)==36,len(c)
        print(f"season {S}: seam at column {t[3]}, strength {t[4]:.2f} (copies' highest {max(r[4] for r in c):.2f}, {sum(r[4]>=t[4] for r in c)} of 36 as high), halves off by {t[5]} and {t[6]}: frame {'FOUND' if t[4]>max(r[4] for r in c) and max(t[5:7])<=3 else 'not established'}")
        print(f"   slides {t[9]}; large shapes {t[7]:.3f} to {t[8]:.3f}, gain {t[8]-t[7]:+.3f}; copies' gain mean {np.mean(g):+.3f}, highest {max(g):+.3f}, {sum(v>=t[8]-t[7] for v in g)} of 36 as high; copies with a slide {sum(bool(r[9]) for r in c)}: {'HELPS' if t[8]-t[7]>max(0,max(g)) else 'not shown to help'}")
