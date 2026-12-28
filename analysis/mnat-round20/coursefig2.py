"""coursefig2.py WORK : gen-course.png, the pitch of GEN without gaps, both sides, folded to one octave"""
import sys,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from course import B,H,R
C=np.load(sys.argv[1]+'/course.npy'); t=np.arange(C.shape[1])*H/R; plt.rcParams.update({'axes.labelcolor':'#e6e6e6','xtick.color':'#bbb','ytick.color':'#bbb','text.color':'#e6e6e6','font.size':11})
f,a=plt.subplots(3,1,figsize=(11,8),facecolor='#0c0c0c')
for q,s in zip(a,(0,300,1200)):
    k=(t>=s)&(t<s+60); q.plot(t[k],C[1][k]*12/B,'.',ms=5,c='#e08040',label='Right side'); q.plot(t[k],C[0][k]*12/B,'.',ms=2.5,c='#60b0ff',label='Left side'); q.set_facecolor('#0c0c0c'); q.set_ylim(0,12); q.set_xlim(s,s+60); q.set_ylabel('Half tones over 45 Hz'); q.set_xlabel('Seconds of GEN'); [z.set_color('#444') for z in q.spines.values()]
l=a[0].legend(loc='lower right',markerscale=3,facecolor='#1a1a1a',edgecolor='#444'); plt.tight_layout(); plt.savefig('gen-course.png',dpi=85,facecolor='#0c0c0c')
