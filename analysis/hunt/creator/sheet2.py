import numpy as np,sys
sys.path.insert(0,'/tmp/work/hunt/creator')
from PIL import Image,ImageDraw
from lib import *
P='PROJECT_FOLDER/viewer/composites/one-offs/'
D=lambda n:np.fromfile(P+n+'.rgb',np.uint8).reshape(-1,3).astype(float)
def wrap(a,w,step=1.):
    n=int(np.ceil(len(a)/w)); W=int(np.ceil(w)); im=np.zeros((n,W,3))
    for r in range(n):
        s=int(round(r*w)); q=a[s:s+W]; im[r,:len(q)]=q
    return im
def st(im):
    x=im-np.percentile(im,1,axis=(0,1)); return np.clip(x/np.maximum(np.percentile(x,99,axis=(0,1)),1)*255,0,255).astype(np.uint8)
S_=lambda s:np.array([[int(r[k] or 0) for k in 'rgb'] for r in by[s]],float)
items=[('quot11',D('quot'),11),('per46',D('per'),46),('fold33',D('fold'),33.33),('fold37',D('fold'),37),('fold30',D('fold'),30),('lanyard',D('lanyard'),18),('recover',D('recover'),13),('recover',D('recover'),54),('upright',D('upright'),19),('bring147',D('bring'),147),('diag210',D('diagonal'),210),
 ('s23 10',S_(23),10),('s22 15',S_(22),15),('s22 25',S_(22),25),('s21',S_(21),23),('s2 15',S_(2),15),('s8 16',S_(8),16.1),('s12 17',S_(12),17.4),('s15 18',S_(15),18),('s15 20',S_(15),20),('s13 28',S_(13),28.4),('s14 24',S_(14),24.4),('s11 20',S_(11),20.3),('s3 24',S_(3),23.8),('s1 35',S_(1),35.3),('s20 13',S_(20),13.1),('s25',S_(25),3),('s24',S_(24),3),('s26',S_(26),15)]
C_=Image.new('RGB',(1500,1300),(60,0,60)); d=ImageDraw.Draw(C_); x=y=5;mh=0
for n,a,w in items:
    im=st(wrap(a,w)); z=max(1,int(200/max(im.shape[:2]))); im=np.kron(im,np.ones((z,z,1),np.uint8)); I=Image.fromarray(im)
    if x+I.width>1490: x=5;y+=mh+18;mh=0
    d.text((x,y),n,fill=(255,255,0)); C_.paste(I,(x,y+12)); x+=max(I.width,60)+8; mh=max(mh,I.height)
C_.save('/tmp/work/hunt/creator/sheet.png')
a=D('lock')-D('relock'); 
def zs(a,L=3000):
    d_=np.diff(a,axis=0); d_-=d_.mean(0); n=len(d_); F=np.abs(np.fft.rfft(d_,1<<18,axis=0))**2; ac=np.fft.irfft(F,1<<18,axis=0)[:L]; ac/=ac[0]; return ac*n**.5
z=zs(a); 
for c in range(3): k=np.argsort(-np.abs(z[2:,c]))[:6]+2; print('lock-relock ch',c,[(int(i),round(z[i,c],1)) for i in k])
Image.fromarray(st(wrap(a,197.36))).resize((790,1004),0).save('/tmp/work/hunt/creator/lock_minus_relock.png')
