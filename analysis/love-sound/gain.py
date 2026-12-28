# ADDED AFTER the marks: how loud was it made?  In blocks that are not damaged: share of samples in between the two levels
# (more than a quarter of the way from either), and the jump spread B again.  usage: python3 -I gain.py WORK
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,sounds_lib as sl,measure as m
W=sys.argv[1]
def rep(n,x,lo,hi):
    w=hi-lo; k=len(x)//576; y=x[:k*576].reshape(-1,576); d=np.minimum(np.abs(y-lo),np.abs(y-hi)); good=(d<.19*w).mean(1)>.85
    o=m.flat(x,True); b=o['jumps'][good[np.minimum(o['mid']//576,k-1)]] if 'jumps' in o else np.array([0.])
    b=b[b>.5*np.median(b)] if len(b) else b
    if good.sum()<20 or len(b)<20: print(n,'almost no block sits at two levels',sep='\t'); return
    print(n,'undamaged blocks %.2f'%good.mean(),'between levels %.4f'%(d[good]>.25*w).mean(),'B there %.3f'%((np.percentile(b,75)-np.percentile(b,25))/np.median(b)),sep='\t',flush=True)
rep('LOVE',np.fromfile(W+'/LOVE.f32','f4'),-.595,-.115)
for n in ('saints','joy','greensleeves','homesick','speech'):
    x=np.fromfile(f'{W}/{n}_0_clip.f32','f4')*2
    for g in (20,30,40,50,60): rep(f'{n} {g} dB',sl.chain(np.clip(x*10**(g/20),-1,1)*.5,W),-.47,.47)
