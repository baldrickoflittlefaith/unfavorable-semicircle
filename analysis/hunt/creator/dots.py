import numpy as np,subprocess,glob
P='PROJECT_FOLDER/one-offs/'
out={}
for n,g in (('lock','first-channel/*LOCK-P5*'),('relock','second-channel/RELOCK*')):
    f=glob.glob(P+g)[0]; p=subprocess.Popen(['ffmpeg','-v','error','-nostdin','-threads','2','-i',f,'-map','0:v:0','-fps_mode','passthrough','-pix_fmt','gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
    pos=[];dep=[];bar=[];mean=[]
    while True:
        b=p.stdout.read(2500*2000)
        if not b: break
        a=np.frombuffer(b,np.uint8).reshape(-1,50,50).astype(np.int16); m=np.median(a.reshape(len(a),-1),axis=1); d=m[:,None]-a[:,:48].reshape(len(a),-1)
        k=d.argmax(1); pos.append(k); dep.append(d.max(1)); bar.append(m-a[:,48:].mean((1,2))); mean.append(m)
    out[n]=[np.concatenate(x) for x in(pos,dep,bar,mean)]
np.savez('WORK_FOLDER/hunt/creator/dots.npz',**{f'{n}_{k}':v for n,o in out.items() for k,v in zip(('pos','dep','bar','mean'),o)})
for n,(pos,dep,bar,mean) in out.items():
    print(n,len(pos),'depth pct',np.percentile(dep,[5,25,50,75,95]),'bar pct',np.percentile(bar,[1,25,50,75,99]))
    ok=dep>=8; q=pos[ok]; H=np.bincount(q,minlength=2400); E=len(q)/2400; print(' with dot',ok.sum(),'chi2/dof',((H-E)**2/E).sum()/2399,'top',[(int(i%50),int(i//50),int(H[i])) for i in np.argsort(-H)[:12]])
    x,y=q%50,q//50; 
    for nm,v in(('x',x),('y',y)): 
        u=v-v.mean(); print(' ',nm,'autocorr z',[round(float((u[l:]*u[:-l]).mean()/u.var()*len(u)**.5),1) for l in(1,2,3,197,198,50)])
a,b=out['lock'],out['relock']; ok=(a[1]>=8)&(b[1]>=8); print('same dot place in LOCK and RELOCK',(a[0][ok]==b[0][ok]).mean(),ok.sum(),'chance',1/2400)
