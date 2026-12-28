"""run5.py check | SEASON... SHARE OF : the missing fifths of the copies of straighten4. From the project folder, PYTHONPATH=analysis/straighten4, S2_TMP=<here>/s2. Writes only here. work/straighten4/all: the layouts that straighten4 writes to S2_TMP/all"""
import os,sys; HERE=os.path.dirname(os.path.abspath(__file__)); ARGS5=sys.argv[1:]; sys.argv=sys.argv[:1]
from lib4 import *
import lib4
OLD='work/straighten4/all/'; net=getnet('analysis/straighten2/weights/net.pt'); os.makedirs(HERE+'/all',exist_ok=True)
def go(x,S,W,kd,sd,f,out):
    c=100+sd; y=make_copy(x,kd,sd,W); hid=folds(N,c)==f; t=time.time(); p,A,d=everything(net,y,W,hid=hid,seed=10*c+f+1); i,u,v=pairs(y,p,W,hid)
    np.savez_compressed(out+'.tmp.npz',pos=p,x=y,hid=hid,W=W); os.replace(out+'.tmp.npz',out); return p,y,hid,1-u.sum()/v.sum(),shape(y,p,W,hid),time.time()-t
if ARGS5[0]=='check':
    for S,kd,sd in (('4','turned',3),('16','turned',1)):
        W=WIDTH[S]; p,y,h,s,q,t=go(part(colours(S),N),S,W,kd,sd,0,f'{HERE}/s2/check-{S}.npz'); z=np.load(f'{OLD}{S}-{W}-{kd}-{sd}-{100+sd}-0.npz'); r=done()[(S,W,kd,sd,100+sd,0)]
        print(S,kd,sd,f'score {s:.4f} recorded {r[2]:.4f}; empty {p[-1]+1-len(p)} recorded {r[3]:.0f}; positions differ {(p!=z["pos"]).sum()}, colours {(y!=z["x"]).sum()}, hidden {(h!=z["hid"]).sum()}; {t:.0f} s',flush=True)
else:
    a,b=int(ARGS5[-2]),int(ARGS5[-1]); start=float(open(HERE+'/start').read())
    KIND={'turned':20,'pieces':10,'moved':6}; mixed=[(k,s) for _,k,s in sorted(((s-.5)/n,k,s) for k,n in KIND.items() for s in range(1,n+1))]
    J=[(S,f,k,s) for S in ARGS5[:-2] for f in range(1,5) for k,s in mixed][a::b]
    for S,f,k,s in J:
        W=WIDTH[S]; o=f'{HERE}/all/{S}-{W}-{k}-{s}-{100+s}-{f}.npz'
        if os.path.exists(o): continue
        if time.time()-start>3.75*3600: print('time is up before',S,f,k,s); break
        r=go(part(colours(S),N),S,W,k,s,f,o); print(S,f,k,s,'%.0f s'%r[-1],time.strftime('%H:%M'),flush=True)
