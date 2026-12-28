"""python3 -I lagmap.py tab.npz out.png : local match strength, lag (up) against position (right), one strip per season"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layout import *
from PIL import Image,ImageDraw
T=load(sys.argv[1]); out=[]; 
for s,lo,hi in ((16,60,125),(17,60,125),(4,45,110),(5,45,110),(6,45,110),(7,45,110),(9,40,105),(10,40,105)):
    x=T['rgb'][T['season']==s].astype(float); n=len(x); L=np.arange(lo,hi+1)
    r=np.argsort(np.argsort(x@[.3,.6,.1]))/n; x=np.c_[x/x.std(0)*.3,r]          # colour plus rank, so bright patches do not dominate
    k=np.ones(5)/5; x=np.stack([np.convolve(x[:,c],k,'same') for c in range(4)],1); w=301; loc=np.ones(601)/601
    x-=np.stack([np.convolve(np.pad(x[:,c],300,'edge'),loc,'valid') for c in range(4)],1)
    M=np.zeros((len(L),n)); W=np.hanning(w); W/=W.sum()
    for a,l in enumerate(L):
        cv=np.convolve((x[l:]*x[:-l]).sum(1),W,'same'); M[a,l:]=cv
    M/=np.convolve((x**2).sum(1),W,'same')+1e-9; b=M[:,150:].argmax(0)+lo
    print(s,'best lag every 250:',b[100::250].tolist())
    I=M[:,::4]; I=(I-I.min(0))/(np.ptp(I,0)+1e-9); im=Image.fromarray((I[::-1]*255).astype(np.uint8)).resize((I.shape[1],len(L)*3),0).convert('RGB'); d=ImageDraw.Draw(im)
    for l in range(lo,hi,10): 
        if l%10==0: d.line([(0,(hi-l)*3+1),(12,(hi-l)*3+1)],fill=(255,0,0)); d.text((14,(hi-l)*3-5),str(l),fill=(255,60,0))
    d.text((60,2),f'season {s}',fill=(0,255,0)); out.append(im)
H=out[0].height; C=Image.new('RGB',(1900*2,(H+4)*4))
for a,m in enumerate(out): C.paste(m,(1900*(a%2),(a//2)*(H+4)))
C.save(sys.argv[2])
