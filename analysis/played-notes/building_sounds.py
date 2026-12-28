"""building_sounds.py FOLDER SHARE(0|1): the made sounds of the building stage and their tones, into ev6 of the present folder"""
import sys,os,numpy as np; P,part=sys.argv[1],int(sys.argv[2]); sys.path.insert(0,P); from notes import *; from synth import *; from nonmusic import *; import measure
os.makedirs('ev6',exist_ok=True)
if part==0:
    J=[(k,s) for s in range(300,312) for k in NON+['music']*4]
    for j,(k,s) in enumerate(J):
        r=np.random.default_rng([s,j,7]); d=r.choice([12,25,60,120]); y=render(score(r,d),r,d) if k=='music' else made(k,r,d)
        if len(y)<FS*3 or np.std(y)==0: continue
        x,fs=harm(y,r,speed=r.choice([1,1.5,2,4,10]),gain=r.choice([0,3,30,100]),noise=r.choice([0,.3,1,2]),cut=r.choice([0,1000,3000])); np.save(f'ev6/{"music" if k=="music" else "non"}-{k}-{j}.npy',tones(x,fs))
else:
    for s in range(200):
        r=np.random.default_rng([s,41]); d=int(r.choice([12,20,40,60])); m=int(r.integers(4,30)); F=100*2**r.uniform(0,3.5,m); ev=[]; t=0
        while t<d: l=r.uniform(.15,.8); [ev.append((t,l,f,1)) for f in r.choice(F,r.integers(1,3))]; t+=l
        y=render(ev,r,d,drums=bool(r.integers(2)),vib=0); x,fs=harm(y,r,gain=r.choice([0,3,30,100]),noise=r.choice([0,.3,1]),cut=r.choice([0,3000])); np.save(f'ev6/non-freetones{m}-{s}.npy',tones(x,fs))
    for n in "DELOCK REDLOC RETIO BRINE HOLDOUT GOLDEN HULL BROAD".split():
        z=np.load(f'dec/{n}.npz'); ch,fs,st=measure.channels(z['a'],int(z['fs'])); np.save(f'ev6/{"music" if n in("DELOCK","REDLOC","RETIO") else "non"}-real{n}.npy',tones(ch[0][1],fs))
