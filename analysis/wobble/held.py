"""Step 1 F of CHECKS.txt: single held patterns.  nice PY -I -B analysis/wobble/held.py W/LOCK.f32 W/control.f32 > analysis/wobble/held.txt   (control.f32: left by control.py, 5e1085c4 backwards)"""
import sys, numpy as np
sys.path[:0]=["analysis/wobble","analysis/lock-right"]; import match as M
def held(b,quiet):
    """averages of runs of 3 or more like blocks; b: steps, blocks x 160"""
    e=np.sqrt((b*b).sum(1)); same=np.zeros(len(b),bool); same[1:]=((b[1:]*b[:-1]).sum(1)/(e[1:]*e[:-1]+1e-12)>.9)&(e[1:]>quiet)&(e[:-1]>quiet); out=[]; i=0
    while i<len(b):
        j=i+1
        while j<len(b) and same[j]: j+=1
        if j-i>=3: out.append((i,j-i,b[i+(j-i>4):j].mean(0)))
        i=j
    return out
def spec(h): q=np.array([z[2]-z[2].mean() for z in h]); return np.fft.rfft(q/np.sqrt((q*q).sum(1,keepdims=True)),axis=1)
def lock(path): v=M.right(path)[0][15:]; return held(v[:len(v)//160*160].reshape(-1,160),.02)
def best(a,l):
    A,Lk=spec(a),spec(l); m=(0,)
    for i,q in enumerate(A):
        for d,w in (("forwards",q),("backwards",-np.conj(q))):                       # steps change sign when read backwards
            r=np.fft.irfft(Lk*np.conj(w),160,axis=1); k=np.unravel_index(r.argmax(),r.shape); m=max(m,(float(r[k]),d,a[i][0],a[i][1],l[k[0]][0],l[k[0]][1],int(k[1])))
    return m
L=lock(sys.argv[1]); C=lock(sys.argv[2]); print("held patterns: LOCK",len(L),"planted",len(C)); print("columns: best likeness, direction, clip block, blocks held, LOCK block, blocks held, turn")
r=spec(L); w=-np.conj(r); y=max(float(np.fft.irfft(r*np.conj(q),160,axis=1).max()) for q in w); print("yardstick, LOCK backwards against LOCK: %.3f"%y)
for k,(x,lab,cnt) in sorted(M.sounds("all").items(),key=lambda t:-t[1][2]):
    o=M.grid(x); u=np.diff(x,prepend=0)[o:]; b=u[:len(u)//160*160].reshape(-1,160); h=held(b,.05); n=int((np.sqrt((b*b).sum(1))>.05).sum()); s=sum(z[1] for z in h)
    if len(h)<1 or s<.3*n: continue
    print(k,lab,f"x{cnt}: blocks with sound {n}, held {s}, patterns {len(h)}; LOCK",tuple(round(v,3) if isinstance(v,float) else v for v in best(h,L)),("| planted "+str(best(h,C))) if k=="5e1085c4" else "",flush=True)
