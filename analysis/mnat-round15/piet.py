"""Does any flat picture run as a program in Piet, the language of coloured blocks?   PY -B analysis/mnat-round15/piet.py > analysis/mnat-round15/piet.txt    (marks in CHECKS.txt, 4). The interpreter was written here from the public description of the language."""
import numpy as np; from scipy import ndimage as nd
Z=np.load("analysis/shared-sources/set.npz"); HUE=[(1,0,0),(1,1,0),(0,1,0),(0,1,1),(0,0,1),(1,0,1)]; PAL=np.array([[(255 if b else o) if l<2 else (192 if b else 0) for b in h] for l,o in((0,192),(1,0),(2,0)) for h in HUE]+[[255]*3,[0]*3],float)      # 0-17: lightness*6+hue; 18 white, 19 black
def codes(a,strict=False):
    d=((a.reshape(-1,1,3)-PAL)**2).sum(-1) if a.size<4e5 else np.concatenate([((x[:,None]-PAL)**2).sum(-1) for x in np.array_split(a.reshape(-1,3),40)]); c=d.argmin(1)
    if strict: c[d.min(1)>40**2]=18
    return c.reshape(a.shape[:2])
D=[(0,1),(1,0),(0,-1),(-1,0)]
def run(c,steps=20000):
    h,w=c.shape; L=np.zeros((h,w),int); n=0
    for k in np.unique(c):
        if k<18: l,m=nd.label(c==k); L[l>0]=l[l>0]+n; n+=m
    S=nd.find_objects(L); size=np.bincount(L.ravel()); ex={}; st=[]; out=[]; dp,cc,y,x=0,0,0,0
    if c[0,0]>=18: return ""
    def edge(b,dp,cc):
        if (b,dp,cc) not in ex:
            s=S[b-1]; q=np.argwhere(L[s]==b)+[s[0].start,s[1].start]; v=q@D[dp]; q=q[v==v.max()]; u=q@D[(dp+(1 if cc else 3))%4]; ex[b,dp,cc]=tuple(q[u.argmax()])
        return ex[b,dp,cc]
    for _ in range(steps):
        b=L[y,x]; tries=0
        while tries<8:
            ey,ex_=edge(b,dp,cc); ny,nx=ey+D[dp][0],ex_+D[dp][1]; slid=False
            if 0<=ny<h and 0<=nx<w and c[ny,nx]==18:
                slid=True; seen=set()
                while True:
                    if (ny,nx,dp,cc) in seen: return "".join(out)
                    seen.add((ny,nx,dp,cc)); my,mx=ny+D[dp][0],nx+D[dp][1]
                    if not(0<=my<h and 0<=mx<w) or c[my,mx]==19: cc^=1; dp=(dp+1)%4; continue
                    ny,nx=my,mx
                    if c[ny,nx]<18: break
                break
            if 0<=ny<h and 0<=nx<w and c[ny,nx]!=19: break
            if tries%2==0: cc^=1
            else: dp=(dp+1)%4
            tries+=1
        else: break
        if not slid:
            p,q=c[y,x],c[ny,nx]; l,u=(q//6-p//6)%3,(q%6-p%6)%6; k=u*3+l
            try:
                if k==1: st.append(int(size[b]))
                elif k==2 and st: st.pop()
                elif k in(3,4,5,6,7,9) and len(st)>1:
                    a,z=st[-1],st[-2]
                    if k in(6,7) and a==0: pass
                    else: del st[-2:]; st.append({3:z+a,4:z-a,5:z*a,6:a and int(z/a),7:a and z%a,9:int(z>a)}[k])
                elif k==8 and st: st.append(int(not st.pop()))
                elif k==10 and st: dp=(dp+st.pop())%4
                elif k==11 and st: cc^=st.pop()&1
                elif k==12 and st: st.append(st[-1])
                elif k==13 and len(st)>1:
                    r,d=st.pop(),st.pop()
                    if 0<d<=len(st): r%=d; st[-d:]=st[-r:]+st[-d:-r] if r else st[-d:]
                    else: st+= [d,r]
                elif k==16 and st: out.append(str(st.pop()))
                elif k==17 and st: v=st.pop(); out.append(chr(v) if 0<=v<1114112 and not 0xd800<=v<0xe000 else "\0")
            except OverflowError: pass
            if st and abs(st[-1])>10**12: st.pop()
        y,x=ny,nx
    return "".join(out)
def longest(s):
    b=t="" 
    for ch in s: t=t+ch if " "<=ch<="~" and not ch.isdigit() else ""; b=t if len(t)>len(b) else b
    return b
ways=lambda c:[np.rot90(q,k) for q in(c,c[:,::-1]) for k in range(4)]
def program(text,h,w,rng):
    a=np.tile(PAL[19],(h,w,1)); k=0; x=0
    for ch in text:
        n=ord(ch); a[:n,x]=PAL[k]; k=(k//6+1)%3*6+k%6; a[:1,x+1]=PAL[k]; k=(k//6+2)%3*6+(k%6+5)%6; x+=2
    a[:1,x]=PAL[k]; return np.clip(a+rng.normal(0,4,a.shape),0,255)
if __name__=="__main__":
    rng=np.random.default_rng(0); T="the time of tomorrow is the bed of tracks and there is always more to see here".split(); g=0
    for i in range(20): j=rng.integers(0,8); t=" ".join(T[j:j+int(rng.integers(4,8))])[:40]; g+=t in run(np.ascontiguousarray(codes(program(t,125,128,rng))))
    print(f"control: programs made here whose sentence was read: {g} of 20",flush=True)
    for k in Z.files:
        a=Z[k].astype(float).clip(0); r=[]
        for strict in(0,1):
            c=codes(a,strict); r+=[(len(longest(o)),len(o),longest(o)) for o in(run(np.ascontiguousarray(q)) for q in ways(c))]
        b=max(r); line=f"{k:32s} characters put out, most {max(x[1] for x in r):6d}; longest printable row {b[0]}"
        if b[0]>=6:
            n=[]
            for i in range(20):
                for f in(rng.permutation(a.reshape(-1,3)).reshape(a.shape),a[rng.permutation(len(a))]): n.append(max(len(longest(run(np.ascontiguousarray(q),20000))) for q in ways(codes(f,0))[:4]))
            line+=f" {b[2][:40]!r}; in 40 disordered copies at most {max(n)}"
        print(line,flush=True)
