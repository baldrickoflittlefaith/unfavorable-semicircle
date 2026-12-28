"""building_compare.py FOLDER: compares two limits of step 2 and five weights of Q on ev6. The last comparison before the gate; it covered the 193 sounds stored at that moment"""
import sys,glob,os,numpy as np; sys.path.insert(0,sys.argv[1]); import notes; from notes import *
F=sorted(glob.glob('ev6/*.npy')); WS=(0,.15,.25,.35,.5)
for zm in (3.5,5.):
    notes.ZMIN=zm; R=[]
    for f in F:
        e=np.load(f); q=pitches(e) if len(e)>9 else np.zeros(0); q,_=strip(q) if len(q) else (q,0)
        k=os.path.basename(f)[:-4]
        if len(q)<6: R.append((k,0,0,[1]*len(WS))); continue
        u,sh=together(e,q)
        if u.max()<4: R.append((k,0,0,[1]*len(WS))); continue
        L,t=grid(q); Q=pairs(q); g=np.random.default_rng(1); X=q+g.uniform(-300,300,(3000,u.max()+1))[:,u]; l=grid(X,DIV[:1])[0][:,0]; y=pairs(X); R.append((k,L[0],L[0]-L[1:9].max(),[(1+(l+w*y>=L[0]+w*Q).sum())/3001 for w in WS]))
    for i,w in enumerate(WS):
        ok=lambda r: r[3][i]<=.001 and r[1]>=3 and r[2]>=0
        print(zm,w,'music',sum(ok(r) for r in R if r[0].startswith('music-music')),'of',sum(r[0].startswith('music-music') for r in R),'| false',[(r[0],round(r[1],1),round(r[2],1)) for r in R if r[0][:3]=='non' and ok(r)],'| p<=.01',sum(r[3][i]<=.01 for r in R if r[0][:3]=='non' and '-10-' not in r[0] and '-14-' not in r[0]),'of',sum(r[0][:3]=='non' for r in R),'|',[(r[0][10:],round(r[3][i],4),round(r[1],1),round(r[2],1)) for r in R if 'music-real' in r[0]],flush=True)
