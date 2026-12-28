"""JALVINSACH: one picture 1,000 wide, or two of 500 in alternate rows?   python3 -B analysis/harvest-marks/jalvinsach_width.py > analysis/harvest-marks/jalvinsach_width.txt
Seen before writing: the picture at 1,000 wide, where level stripes seem to run across column 500. Mark: the stripe period and phase fitted on columns 300 to 495 alone predict the stripes of columns 505 to 585 better than 95% of all other phases and periods from 8 to 16.
Two unrelated pictures predict an arbitrary phase on the right; one picture predicts the same."""
import numpy as np,glob
j=np.fromfile(glob.glob('viewer/composites/**/jalvinsach*.rgb',recursive=True)[0],np.uint8).reshape(250,1000,3); g=(j.max(2)>150)[50:].astype(float); c=g.mean(0); k=np.ones(25)/25; p=c-np.convolve(c,k,'same')
x=np.arange(1000)
def fit(a,b,T):
    s=np.exp(-2j*np.pi*x[a:b]/T); return abs((p[a:b]*s).sum())/(b-a),np.angle((p[a:b]*s).sum())
Ts=np.arange(8,16.001,.01); L=[fit(300,495,T)[0] for T in Ts]; T=Ts[int(np.argmax(L))]; amp,ph=fit(300,495,T); print('stripes left of 500: period %.2f columns, strength %.4f; typical period %.4f'%(T,amp,np.median(L)))
Lr=[fit(505,585,t)[0] for t in Ts]; Tr=Ts[int(np.argmax(Lr))]; print('right of 500, fitted by itself: period %.2f, strength %.4f; typical %.4f'%(Tr,max(Lr),np.median(Lr)))
pred=np.cos(2*np.pi*x/T+ph); c0=np.corrcoef(pred[505:585],p[505:585])[0,1]; al=np.array([np.corrcoef(np.cos(2*np.pi*x[505:585]/t+f),p[505:585])[0,1] for t in np.arange(8,16,.1) for f in np.arange(0,6.28,.2)])
print('left stripes carried on to the right: likeness %.3f; better than %.1f%% of other periods and phases; highest of them %.3f'%(c0,100*np.mean(al<c0),al.max()))
print('phase on the right against the prediction: %.0f degrees of 360'%np.degrees(np.angle(np.exp(1j*(fit(505,585,T)[1]-ph)))))
for a,b in ((0,80),(600,680),(900,980)): print('control, columns %d to %d: likeness %.3f'%(a,b,np.corrcoef(pred[a:b],p[a:b])[0,1]))
