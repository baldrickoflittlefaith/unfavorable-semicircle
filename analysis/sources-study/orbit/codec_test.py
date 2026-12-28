"""Does a 4 px rhythm in brightness plus a 16 px rhythm in colour mean H.264 video, or does JPEG do it too?
Real photos are cut to 906x906, coded as JPEG or H.264, enlarged to 1000 like the BRILL picture, equalised, and measured the same way.
usage: codec_test.py target.jpg workdir image [image...]     needs ffmpeg"""
import sys,os,subprocess,numpy as np,cv2
np.seterr(all='ignore'); P=17.655; f=np.fft.rfftfreq(1<<16)
def strength(im):
    im=im.astype(np.float32); sat=im.max(2)-im.min(2); g=np.median(im,2); ok=sat<25; r=[]
    lum=[];col=[]
    for ax in (0,1):
        G,K=(g,ok) if ax==0 else (g.T,ok.T); w=K[:,1:]&K[:,:-1]; d=np.abs(np.diff(G,axis=1))>4
        s=np.where(w,d,0).sum(0)/np.maximum(w.sum(0),1); c=(sat if ax==0 else sat.T); c=(np.abs(np.diff(c,axis=1))>12).mean(0)
        for v,o in ((s,lum),(c,col)):
            v=v-np.convolve(v,np.ones(31)/31,'same'); v[:16]=0; v[-16:]=0; F=np.abs(np.fft.rfft(v,1<<16))/np.sqrt((v**2).sum()*len(v)+1e-12)
            o.append([F[np.abs(f-(k/P))<.0006].max()/np.median(F) for k in (1,2,3,4,8)]+[F[np.abs(f-(1-16/P))<.0008].max()/np.median(F)])
    return np.mean(lum,0),np.mean(col,0)
def pr(n,r): print(f'{n:34s} grey k=1,2,3,4,8,beat:',*['%5.1f'%x for x in r[0]],' colour:',*['%5.1f'%x for x in r[1]],flush=True)
pr('TARGET',strength(cv2.imread(sys.argv[1])))
W=sys.argv[2]
def eq(im):   # equalise brightness to 12 grey levels, keep strong colour only as thin lines where hue steps, roughly as in the target
    y=cv2.cvtColor(im,cv2.COLOR_BGR2YCrCb); g=cv2.equalizeHist(y[...,0]); g=(g//21*21).astype(np.uint8); o=cv2.merge([g]*3)
    c=y[...,1:].astype(int); e=np.zeros(g.shape,bool)
    for i in (0,1): e[:,1:]|=np.diff(c[...,i],axis=1)!=0; e[1:]|=np.diff(c[...,i],axis=0)!=0
    o[e]=(255,60,0); return o
acc={}
for p in sys.argv[3:]:
    im=cv2.imread(p)
    if im is None: continue
    h,w=im.shape[:2]; k=930/min(h,w)
    if k>1: continue
    im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)[:928,:928]
    v={}
    for q in (30,60,85):
        for nm,ss in (('420',0x220000 ),('444',0x111111)):
            if nm=='420': ss=0x221111
            v[f'jpeg q{q} {nm}']=cv2.imdecode(cv2.imencode('.jpg',im,[1,q,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,ss])[1],1)
    cv2.imwrite(W+'/src.png',im)
    for q in (20,50,80): v[f'webp q{q}']=cv2.imdecode(cv2.imencode('.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q])[1],1)
    J=[('h264 high',['-c:v','libx264'],(24,32)),('h264 baseline',['-c:v','libx264','-profile:v','baseline'],(20,26,32,38)),
       ('h264 baseline no deblock',['-c:v','libx264','-profile:v','baseline','-x264-params','no-deblock=1'],(26,32)),('mpeg4',['-c:v','mpeg4'],(4,12)),('vp8',['-c:v','libvpx','-b:v','0'],(20,40))]
    for nm,o,qs in J:
      for crf in qs:
        qf=['-q:v',str(crf)] if nm=='mpeg4' else ['-crf',str(crf)]+(['-b:v','20M'] if nm=='vp8' else [])
        x=W+('/t.webm' if nm=='vp8' else '/t.mp4')
        subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-i',W+'/src.png','-frames:v','8','-pix_fmt','yuv420p','-threads','2']+o+qf+[x],check=True)
        subprocess.run(['ffmpeg','-v','error','-y','-i',x,'-vf','select=eq(n\\,5)','-frames:v','1',W+'/t.png'],check=True); v[f'{nm} {crf}']=cv2.imread(W+'/t.png')
    for n,a in v.items():
        a=a[6:912,4:910]
        for on,z in (('equalise,then enlarge',cv2.resize(eq(a),(1000,1000),interpolation=cv2.INTER_NEAREST)),('enlarge,then equalise',eq(cv2.resize(a,(1000,1000),interpolation=cv2.INTER_CUBIC)))):
            acc.setdefault(n+' '+on,[]).append(strength(z))
print('photos',len(next(iter(acc.values()))))
for n,r in acc.items(): pr(n,(np.nanmedian([x[0] for x in r],0),np.nanmedian([x[1] for x in r],0)))
