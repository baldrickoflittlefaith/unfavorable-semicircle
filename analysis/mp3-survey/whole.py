# The whole-file test (see CHECKS.txt).  python3 -I whole.py WORK known|sounds PART
import os,sys,re,itertools; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); W,what,part=sys.argv[1],sys.argv[2],int(sys.argv[3])
import numpy as np, lib
B=576; G=1000; N=(G+6)*B; SR=44100
def score(pieces):                                    # pieces: stereo stretches, each starting on the same block grid
    U={}; K={}
    for x in pieces:
        v=lib.views(x)
        if 'mono' in v: v={'mid':v['mono']}
        for s,y in v.items():
            if len(y)<300*B or np.ptp(y)<.002: continue
            _,k,u=lib.grid(y,G); U.setdefault(s,[]).append(u/u.std()); K.setdefault(s,[]).append(k)
    out=[]
    for s,L in U.items():
        u=np.mean(L,0); k=int(u.argmax()); far=np.abs((np.arange(B)-k+288)%B-288)>3; out.append((float((u[k]-u[far].mean())/u[far].std()),k,s,len(L),sum(abs((q-k+288)%B-288)<=1 for q in K[s])))
    return max(out) if out else None
if what=='known':
    sys.argv=['x',W,'-']; sys.path.insert(0,lib.H); import known as q
    i=0
    for out,k,lp,c in itertools.product(range(5),(0,128),(0,2000,4000),('vorbisq4','aac64','aac72','aac96','aac128')):
        i+=1
        if i%3!=part: continue
        g=40 if out%2 else 0; x=np.concatenate([q.src(n,g) for j,n in enumerate(q.N) if j!=out])
        if lp: y=np.fft.rfft(x); f=np.arange(len(y))*SR/len(x); x=np.fft.irfft(y/(1+(f/lp)**16)**.5,len(x))
        a=q.after(q.mp3(x,k,f'w{part}'),c,f'wa{part}')(SR); r=score([a[o:o+N] for o in range(0,len(a)-300*B,N)])
        print(k,c,lp,out,g,'%.1f'%r[0],*r[1:],sep='\t',flush=True)
else:
    sys.argv=['x','0','1']; import survey as s
    rows=[l.rstrip('\n').split('\t') for l in open(lib.H+'/table.tsv')][1:]; todo=[r for r in rows if r[10]!='yes' and float(r[8])>=60]
    F={os.path.splitext(os.path.basename(r[1]))[0].replace('♐','').replace('⊕','').strip():(r,h) for h,(r,n) in s.T.items()}
    for i,t in enumerate(todo):
        if i%3!=part: continue
        r,h=F[t[2]]; f=s.P+r[1]; q=int(r[5]); L=np.concatenate([np.ptp(x[:len(x)//B*B].reshape(-1,B*2),axis=1)>=.002 for x in s.stream(f,q)]); st=s.STEP[q]//B; W1=G+6
        ok=[o for o in range(0,max(1,len(L)-300),st) if L[o:o+W1].mean()>.5]; pick=[]      # starts with sound in more than half; then 12 evenly spaced, not overlapping
        for o in ok:
            if not pick or o-pick[-1]>=W1: pick.append(o)
        if not pick: print(t[0],t[1],t[2],t[4],t[5],'-',sep='\t',flush=True); continue
        pick=sorted({pick[round(j*(len(pick)-1)/11)] for j in range(12)}); c=s.cut(f,q,pick); z=score([s.to(c[o],q,SR)[:N] for o in pick])
        print(t[0],t[1],t[2],t[4],t[5],*(['%.1f'%z[0],*z[1:]] if z else ['-']),sep='\t',flush=True)
