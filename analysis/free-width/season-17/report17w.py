"""report17w.py : season 17 against the marks of the free-width test (CHECKS.txt). From the project folder; S2_TMP: folder with the layouts in all/"""
import glob,os,numpy as np
H='analysis/free-width/season-17'; T=os.environ['S2_TMP']+'/all/'; BLUR=np.exp(-.5*(np.arange(-12,13)/4.)**2); s=open('analysis/straighten4/lib4.py').read(); exec(s[s.index('def shape'):s.index('def one4')]); R={}
for f in glob.glob(H+'/runs*.tsv'):
    for l in open(f):
        v=l.split('\t')
        if v[0]=='case': continue
        c,W,k,sd,ch,fo=v[0],int(v[1]),v[2],int(v[3]),v[4],int(v[5]); z=np.load(f'{T}{c}-{W}-{k}-{sd}-{ch}-{fo}.npz'); R[c,W,k,sd,fo]=(float(v[8]),shape(z['x'],z['pos'].astype(int),W,z['hid']),int(v[9]))
WS=(76,84,92,100,108,116,124,132); L=[('true',0)]+[(k,i) for k,n in (('turned',20),('pieces',10),('moved',6)) for i in range(1,n+1)]
if all(('17',W,k,i,0) in R for W in WS for k,i in L) and all((f'17-{n}{k}',W,'true',0,0) in R for n in ('slow','known') for k in range(1,5) for W in WS):
    b={q:max((R['17',W,*q,0][0],W,R['17',W,*q,0][1]) for W in WS) for q in L}; o={n+str(k):max((R[f'17-{n}{k}',W,'true',0,0][0],W) for W in WS) for n in ('slow','known') for k in range(1,5)}; t=b['true',0]
    h=max(v[0] for q,v in b.items() if q[0]!='true'); u=max(v[2] for q,v in b.items() if q[0]=='turned'); sl=max(v[0] for n,v in o.items() if n[0]=='s'); m1=t[0]>h; m2=t[2]>u and t[0]>sl
    print(f'FREE WIDTH: season {t[0]:.3f} at {t[1]}, shapes {t[2]:.3f}; highest copy {h:.3f}; highest shapes of a turned copy {u:.3f}; highest slow list {sl:.3f}\n  by width',' '.join(f"{W}:{R['17',W,'true',0,0][0]:.3f}" for W in WS)); print('RESULT:','the lead survives' if m1 and m2 else 'undecided' if m1 else 'the lead does not survive'); print('known pictures (100 wide):',o, 'above all copies',sum(v[0]>h for n,v in o.items() if n[0]=='k'))
else: print('free width: not complete',len(R))
