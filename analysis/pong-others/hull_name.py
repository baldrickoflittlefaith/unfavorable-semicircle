"""hull_name.py HULL_BYTES : after test 5, no marks: where HULL and 150399 part, and whether "LPaddle Speed" is heard in 150399 at the place that HULL gives. Prints names of the tutorial and of HULL only."""
import sys;sys.path.insert(0,"analysis/pong-others");import lib,numpy as np
from hull_in import like
c="150399";S=lib.noise(c);D=218085;h=np.clip(np.round(np.load(sys.argv[1])[:22079]),0,255).astype('u1')
print('len S',len(S));y=lib.wave(h,c)
for a in range(0,1500,100):
    s=S[D+a:D+a+100];q=y[a:a+100];print(a,'corr %.2f'%np.corrcoef(s,q)[0,1],'even/odd mean sound %.0f %.0f  hull %.0f %.0f  sd %.0f %.0f'%(s[::2].mean(),s[1::2].mean(),q[::2].mean(),q[1::2].mean(),s.std(),q.std()))
for w in("LPaddle Speed","LPaddle_Speed","LPaddleSpeed "):print(w,'at HULL 4030 in 150399: misfit %.1f'%lib.misfits(c,S,D+4030,13,[w])[0])
rng=np.random.default_rng(1);r=lib.misfits(c,S,D+4030,13,["".join(rng.permutation(list("LPaddle Speed"))) for _ in range(5000)]);print('orders best',r.min(),(r<=lib.misfits(c,S,D+4030,13,["LPaddle Speed"])[0]).sum())
r=np.array([lib.misfits(c,S,p,13,["LPaddle Speed"])[0] for p in range(D+1294,D+22000)]);o=np.argsort(r)[:4];print('best places in stretch',[(int(q)+1294,round(float(r[q]),1)) for q in o])
print('at table 3203:',[(w,round(float(lib.misfits(c,S,3203,13,[w])[0]),1)) for w in("LPaddle Speed","LPaddle_Speed","LODHysteresis")])
print('letters',[round(lib.TAB['alaw'][ord(x)]*128) for x in "LPaddle_Speed LODHysteresis"]);print('heard',S[3207:3220].round())
# where is a two-byte index in 150399? alternation score
n=len(S)//200*200;R=S[:n].reshape(-1,200)
E=lib.wave(np.array([x for w in "FindInBlueprintManager" for x in (ord(w),0)],'u1'),c);k=np.array([np.corrcoef(S[i:i+44],E)[0,1] for i in range(0,len(S)-44)]);print('FindInBlueprintManager two-byte: best',np.sort(k)[-5:].round(2),np.argsort(-k)[:5])
