"""python3 -B figure.py LATE.npz LATE-RGB.npz LATE-GREY.npz LATE-9TO11.npz OUT.png ALL.npz : first and last panel from the files after BRILL 21001, middle one from all"""
import sys,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from dots import *
def get(f):
    Y=load(f)[0]; v,q,d,b=find(Y); return v,q,d+b[v],b
R,C,G,N=map(get,sys.argv[1:5]); plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'font.family':'DejaVu Sans'}); blue,orange,grey='#2a6fbb','#d9741a','#8a8a8a'
f,a=plt.subplots(1,3,figsize=(13,4.3),constrained_layout=True)
def n(x): return np.bincount(np.bincount(x[0],minlength=len(x[3])),minlength=14)[:14]/len(x[3])*100
a[0].bar(np.arange(14),n(R),color=blue,width=.8,label='Real videos'); a[0].plot(np.arange(14),n(C),'o',color=orange,label='Simulated: always ten'); a[0].plot(np.arange(14),n(N),'_',color=grey,ms=12,mew=2,label='Simulated: nine to eleven')
a[0].set(xlim=(3.4,12.6),xlabel='Dots found in a video',ylabel='% of videos',title=f'How many: {len(R[3]):,} videos'); a[0].legend(frameon=False,loc='upper left',fontsize=9)
R0=R; R=get(sys.argv[6]); s=(R[3][R[0]]<=90)&(R[2]>=110); h=np.bincount(R[1][s],minlength=2500).reshape(50,50); im=a[1].imshow(h,cmap='Blues',vmin=0,interpolation='nearest'); a[1].set(title=f'Where: {s.sum():,} bright dots',xlabel='Column',ylabel='Row'); f.colorbar(im,ax=a[1],shrink=.85,label='Dots at each place'); a[1].spines[:].set_visible(False)
R=R0; e=np.arange(40,248,8)
for x,c,l,w in ((R,blue,'Real dots',2.6),(C,orange,'Simulated: random red, green, blue',1.6),(G,grey,'Simulated: random grays',1.6)):
    k=(x[3][x[0]]<30); y=np.histogram(x[2][k],e)[0]/len(x[2][k])*100; a[2].plot((e[1:]+e[:-1])/2,y,color=c,lw=w,label=l)
a[2].set(xlabel='Brightness of the dot (16 black, 235 white)',ylabel='% of dots',title=f'How bright, in the {np.sum(R[3]<30):,} darkest videos',ylim=(0,None)); a[2].set_ylim(0,a[2].get_ylim()[1]*1.3); a[2].legend(frameon=False,fontsize=9,loc='upper left')
f.savefig(sys.argv[5],dpi=110)
