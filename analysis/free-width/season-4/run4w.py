"""run4w.py check | timing A | FOLDS A : season 4 and its 36 copies at the seven widths other than 92. A: number of the process. Shows no score, except those of the recorded runs in check. Writes only here. See go.sh. work/straighten4/all: the layouts that straighten4 writes to S2_TMP/all; work/free-width/all: those of free-width"""
import os,sys,traceback; HERE=os.path.dirname(os.path.abspath(__file__)); ARGW=sys.argv[1:]; sys.argv=sys.argv[:1]
from lib4 import *
WS=(76,84,100,108,116,124,132); net=getnet('analysis/straighten2/weights/net.pt'); KW={'turned':20,'pieces':10,'moved':6}
ORD=[('true',0)]+[(k,s) for _,k,s in sorted(((s-.5)/n,k,s) for k,n in KW.items() for s in range(1,n+1))]
def go(S,W,kd,sd,f,out):
    c=1 if kd=='true' else 100+sd; y=make_copy(part(colours(S),N),kd,sd,WIDTH[S]); hid=folds(N,c)==f; p,A,d=everything(net,y,W,hid=hid,seed=10*c+f+1)
    np.savez_compressed(out+'.tmp.npz',pos=p,x=y,hid=hid,W=W); os.replace(out+'.tmp.npz',out); return p,y,hid
if ARGW[0]=='check':
    O='work/'
    for S,W,kd,sd,src,tab in (('4',92,'turned',3,'straighten4','analysis/straighten4/runs.tsv'),('5',124,'turned',1,'free-width','analysis/free-width/runs.tsv')):
        t=time.time(); p,y,h=go(S,W,kd,sd,0,f'{HERE}/s2/check-{S}-{W}.npz'); t=time.time()-t; z=np.load(f'{O}{src}/all/{S}-{W}-{kd}-{sd}-{100+sd}-0.npz'); lib.TAB=tab; r=done()[(S,W,kd,sd,100+sd,0)]; i,u,v=pairs(y,p,W,h)
        print(S,W,kd,sd,f'score {1-u.sum()/v.sum():.4f} recorded {r[2]:.4f}; empty {p[-1]+1-len(p)} recorded {r[3]:.0f}; positions differ {(p!=z["pos"]).sum()}, colours {(y!=z["x"]).sum()}, hidden {(h!=z["hid"]).sum()}; {t:.0f} s',flush=True)
else:
    J=[(1,k,1,W) for W in WS for k in KW] if ARGW[0]=='timing' else [(f,k,s,W) for f in range(int(ARGW[0])) for k,s in ORD for W in WS]
    for f,k,s,W in J:
        nm=f'4-{W}-{k}-{s}-{1 if k=="true" else 100+s}-{f}'; o=f'{HERE}/all/{nm}.npz'
        if os.path.exists(o): continue
        if time.strftime('%m%d%H%M')>'12270740': print('time is up before',nm,flush=True); break
        try: os.close(os.open(f'{HERE}/claims/{nm}',os.O_CREAT|os.O_EXCL))      # the other process has it
        except FileExistsError: continue
        t=time.time()
        try: go('4',W,k,s,f,o); print('done',nm,'%.1f s'%(time.time()-t),time.strftime('%H:%M'),'card %.2f GB'%(torch.cuda.max_memory_reserved()/2**30),flush=True)
        except Exception: print('FAILED',nm,flush=True); traceback.print_exc()
