"""E, F, J, K1 of CHECKS.txt: colours. Use: python3 -I colours.py PROJECT FOLDER   (FOLDER keeps the averaged frames)"""
import sys,os,subprocess,resource,numpy as np
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30)); P,W=sys.argv[1:3]
A=P+"/archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/"
def yuv(src,name,w=50,h=50):
    f=f"{W}/{name}.npy"
    if not os.path.exists(f):
        n=w*h*3//2;p=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-threads","2","-i",src,"-map","0:v:0","-fps_mode","passthrough","-pix_fmt","yuv420p","-f","rawvideo","-"],stdout=subprocess.PIPE);L=[]
        while b:=p.stdout.read(n*4096): a=np.frombuffer(b,np.uint8).reshape(-1,n);L.append(np.stack([a[:,:w*h].mean(1),a[:,w*h:w*h*5//4].mean(1),a[:,w*h*5//4:].mean(1)],1))
        np.save(f,np.concatenate(L).astype("f4"))
    return np.load(f)
def rgb(a,rule):
    y=(a[:,0]-16)*255/219;u=(a[:,1]-128)*255/224;v=(a[:,2]-128)*255/224
    return np.stack([y+1.402*v,y-.344136*u-.714136*v,y+1.772*u] if rule==601 else [y+1.5748*v,y-.187324*u-.468124*v,y+1.8556*u],1)
def like(x,lag): a,b=x[:-lag]-x[:-lag].mean(),x[lag:]-x[lag:].mean(); return (a@b)/np.sqrt((a@a)*(b@b))
print("E. FORM"); F=[yuv(A+f"FORM series/♐FORM {i}.mp4",f"form{i}") for i in range(3)]; J=np.concatenate(F)
print("  frames",[len(f) for f in F],"= rows and rest",divmod(len(J),1664))
for i,f in enumerate(F): print(f"  FORM {i}: Y mean {f[:,0].mean():.2f} spread {f[:,0].std():.2f}, 0.5 to 99.5% {np.percentile(f[:,0],[.5,99.5]).round(1)}; U spread {f[:,1].std():.1f}, V spread {f[:,2].std():.1f}")
m=len(J)//1664; im=J[:m*1664].reshape(m,1664,3); inner=im[:,:1648]
print("  columns 0-1647: Y from 81 to 83 in %.4f of pixels, median %.1f"%(((inner[...,0]>80.5)&(inner[...,0]<83.5)).mean(),np.median(inner[...,0])))
print("  mean Y by column, last 24:",im[:,-24:,0].mean(0).round(1)); print("  spread of Y by column, last 24:",im[:,-24:,0].std(0).round(1))
for c,n in enumerate("YUV"): print("  likeness of rows, one row apart, inner columns",n,np.round(like(inner[...,c].ravel(),1648),3))
for a,b in ((1656,1664),(1648,1656),(800,808)):
    e=im[:,a:b,0]; dark=np.median(e)-0; lo,hi=np.percentile(e,[2,98]); mid=(lo+hi)/2; s=e>mid; r=np.arange(m); tr=(r//8)%2==1; k=0;n=0
    for q in range(8):
        for c in range(8):
            t=s[tr&(r%8==q),c].mean()>.5; v=s[~tr&(r%8==q),c]; k+=(v==t).sum(); n+=len(v)
    print(f"  columns {a} to {b-1}: Y 2% {lo:.1f}, 98% {hi:.1f}; row modulo 8 and column foretell light or dark in {k} of {n} = {k/n:.4f}; commonest alone {max(s[~tr].mean(),1-s[~tr].mean()):.4f}")
np.save(W+"/form-picture.npy",im)
print("  pattern (row modulo 8, last 8 columns), share of light:"); print(np.array([[ (im[np.arange(m)%8==q,1656+c,0]>(np.percentile(im[:,1656:,0],2)+np.percentile(im[:,1656:,0],98))/2).mean() for c in range(8)] for q in range(8)]).round(2))
# Added after the first run: the test above asked for light against dark, but the dots are either black or bright, so it could not answer. A point is now part of a dot if Y is outside 80.5 to 83.5.
d=(im[...,0]<80.5)|(im[...,0]>83.5); c=d.mean(0); mid=np.nonzero(c<.02)[0]; print("  columns with under 2% outside 80.5 to 83.5: from",mid[0],"to",mid[-1],", all but",mid[-1]-mid[0]+1-len(mid),"; share of points there with Y inside %.5f of %d"%((~d[:,mid[0]:mid[-1]+1]).mean(),d[:,mid[0]:mid[-1]+1].size)," spread of U %.1f, of V %.1f"%tuple(im[:,mid[0]:mid[-1]+1,1:].std((0,1))))
z=d[:,mid[-1]+1:]; z=z[:,-48:]; r=np.arange(m); odd=(r//8)%2==1
def foretell(z):
    k=n=0
    for q in range(8):
        for cc in range(8): t=z[odd&(r%8==q)][:,cc::8].mean()>.5; v=z[~odd&(r%8==q)][:,cc::8]; k+=(v==t).sum(); n+=v.size
    return k,n,round(k/n,4)
print("  last 48 columns, dot or not by row modulo 8 and column modulo 8: foretold",foretell(z),"commonest alone",round(max(z.mean(),1-z.mean()),4)); print("  the last 8 columns only",foretell(z[:,-8:]))
for q in range(8): print("     ","".join("#" if z[r%8==q][:,cc::8].mean()>.5 else "." for cc in range(8)),[round(float(z[r%8==q][:,cc::8].mean()),2) for cc in range(8)])
Y=im[...,0]; cy=[]
for a in range(8):
    for b in range(8):
        if min(z[r%8==(a+i)%8][:,(b+j)%8::8].mean() for i in range(2) for j in range(2))>.9: cy.append((a,b))
print("  black (Y under 40) share of points in the last 48 columns, by video:",[round(float((Y[a:b,-48:]<40).mean()),3) for a,b in ((0,68),(69,136),(137,205))])
print("F. COLOUR RULE: share of frames more than 10 levels outside 0 to 255, BT.601 and BT.709")
for n in ("GEN","NODE","CFO","PORT","RUN","COEF"):
    a=yuv(A+f"♐{n}.mp4",n.lower()); print("  ",n,*[round(float(((rgb(a,r)<-10)|(rgb(a,r)>265)).any(1).mean()),5) for r in (601,709)],"typical difference",round(float(np.abs(rgb(a,601).clip(0,255)-rgb(a,709).clip(0,255)).mean()),1))
g=yuv(A+"♐GEN.mp4","gen"); keep=np.arange(len(g))%6!=5; g=rgb(g[keep],601)[:49920].reshape(208,240,3).clip(0,255)
q=np.round(g).astype(int); u,c=np.unique(q.reshape(-1,3),axis=0,return_counts=True); o=c.argsort()[::-1][:6]; print("   GEN commonest colours (BT.601)",[(tuple(map(int,u[i])),int(c[i])) for i in o])
b=np.abs(g-u[o[0]]).max(-1)<=6; lab=np.zeros(b.shape,int);k=0;S=[]
for i,j in zip(*np.nonzero(b)):
    if lab[i,j]: continue
    k+=1;st=[(i,j)];lab[i,j]=k;n=0
    while st:
        y,x=st.pop();n+=1
        for yy,xx in ((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
            if 0<=yy<208 and 0<=xx<240 and b[yy,xx] and not lab[yy,xx]: lab[yy,xx]=k;st.append((yy,xx))
    S.append(n)
print("   patches of that colour (within 6 levels): sizes",sorted(S,reverse=True)[:25],"share of picture",round(b.mean(),3))
for i,n in enumerate("RGB"): h=g[...,i]; print("   GEN",n,"mean",h.mean().round(1),"spread",h.std().round(1),"fine detail (difference from the mean of the 4 neighbours), spread",(h[1:-1,1:-1]-(h[2:,1:-1]+h[:-2,1:-1]+h[1:-1,2:]+h[1:-1,:-2])/4).std().round(2))
print("J. AZO 0")
for n,s,cy in (("archive.org",A+"AZO series/♐AZO 0 -drXzHKp0xVg.mp4","azo0-old"),("channel",P+"/sources/web-finds/third-channel-live/AZO 0 - gZ5qUx1h9m8.mp4","azo0-live")):
    a=yuv(s,cy); d=np.abs(np.diff(a,axis=0)).max(1)>3; e=np.r_[0,np.nonzero(d)[0]+1,len(a)]; L=np.diff(e); o=L.argsort()[::-1][:4]; print("  ",n,len(a),"frames; longest runs of one colour",[(int(L[i]),"from frame",int(e[i]),"=%.1f s"%(e[i]/(29.97 if "arch" in n else 30))) for i in o])
o,l=(yuv("",q) for q in ("azo0-old","azo0-live")); dig=lambda a:np.round(rgb(a,601)/16).clip(0,15).astype(int); O,V=dig(o),dig(l); O=O[:,0]*16+O[:,2]; V=V[:,0]*16+V[:,2]; k=np.nonzero(np.arange(len(V))%6!=4)[0]; t=np.round((k+.5)*30000/1001/30-.5).astype(int); t=t.clip(0,len(O)-1); bad=O[t]!=V[k]; best=np.minimum.reduce([O[(t+q).clip(0,len(O)-1)]!=V[k] for q in (-1,0,1)]); fr=(t>=52586)&(t<52586+161)
print("   letters",len(k),"| during the still frames",fr.sum(),"of which wrong",(best&fr).sum(),"| wrong elsewhere, one frame of play allowed",(best&~fr).sum())
print("K. NEO: length of the lines"); t=open(P+"/analysis/widths-and-delock/texts/neo.txt","rb").read(); l=np.array([len(x)+1 for x in t.split(b"\n")]); full=l[l>60]; v=np.frombuffer(t,np.uint8).astype(float)
print("   lines longer than 60:",len(full),"middle",np.median(full),"commonest",np.bincount(full).argsort()[::-1][:6]); rng=np.random.default_rng(1)
def comb(v): x=v-v.mean(); n=1<<21; f=np.fft.rfft(x,n); r=np.fft.irfft(np.abs(f)**2)[:200]; r/=r[0]; q=r[40:200]; return [(int(i+40),round(float(q[i]),3)) for i in q.argsort()[::-1][:5]],"middle",round(float(np.median(q)),4)
print("   likeness of the text with itself, best distances 40 to 199",comb(v)); w=b"\n".join(bytes(rng.permutation(np.frombuffer(x[:-1],np.uint8).copy()))+x[-1:] for x in t.split(b"\n")); print("   letters shuffled inside each line",comb(np.frombuffer(w,np.uint8).astype(float)))
