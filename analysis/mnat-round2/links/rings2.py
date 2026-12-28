"T3b: are BRILL B's ringed dots single dots after a 3 x 3 outline filter? Run from the project folder; writes brill-b-rings.png."
import numpy as np,itertools,sys,runpy,subprocess
def frame(f,n):
    b=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-map","0:v:0","-frames:v",str(n),"-pix_fmt","yuv420p","-fps_mode","passthrough","-f","rawvideo","-"],stdout=subprocess.PIPE).stdout
    k=len(b)//3750;a=np.median(np.frombuffer(b,np.uint8)[:k*3750].reshape(k,3750),0);return a[:2500].reshape(50,50),a[2500:3125].reshape(25,25),a[3125:].reshape(25,25)
def yuv(c):
    r,g,b=np.asarray(c,float)/255;y=.299*r+.587*g+.114*b;return np.array([16+219*y,128+112*(b-y)/.886,128+112*(r-y)/.701])
f="one-offs/first-channel/♐BRILL B-mfcsGt2BZs8.mp4";Y,U,V=frame(f,1500);G=np.array([np.median(Y),np.median(U),np.median(V)])
S=[(1,23),(14,12),(15,38),(19,26),(24,49),(32,0),(42,42),(43,36),(45,0),(48,24)]
N="black blue green cyan red magenta yellow white".split();C=[tuple(255*(i>>s&1) for s in(2,1,0)) for i in range(8)]
def paint(site,ring,mid,edge):
    F=np.tile(G[:,None,None],(1,50,50)).astype(float);y,x=site
    for i in range(y-1,y+2):
        for j in range(x-1,x+2):
            if (0<=i<50 and 0<=j<50) and (edge or (0<i<49 and 0<j<49)):F[:,i,j]=mid if (i,j)==(y,x) else ring
    return F[0],F[1].reshape(25,2,25,2).mean((1,3)),F[2].reshape(25,2,25,2).mean((1,3))
def err(site,m):
    y,x=site;a=slice(max(0,y-2),y+3),slice(max(0,x-2),x+3);b=slice(max(0,y-2)//2,(y+2)//2+1),slice(max(0,x-2)//2,(x+2)//2+1)
    return ((m[0]-Y)[a]**2).sum(),((m[1]-U)[b]**2).sum()+((m[2]-V)[b]**2).sum()
tot={k:np.zeros(2) for k in("corner","corner, edge lines treated too","free ring, same colour numbers in the middle","free ring, negative middle","ground only")}
ch=[]
for s in S:
    r=[];
    for i,c in enumerate(C):r.append((sum(err(s,paint(s,yuv(c),yuv([255-v for v in c]),False))),i))
    r.sort();i=r[0][1];c=C[i];ch.append(i);tot["corner"]+=err(s,paint(s,yuv(c),yuv([255-v for v in c]),False))
    tot["corner, edge lines treated too"]+=min((err(s,paint(s,yuv(c),yuv([255-v for v in c]),True)) for c in C),key=sum)
    fr=[(sum(err(s,paint(s,yuv(c),m(yuv(c)),False))),err(s,paint(s,yuv(c),m(yuv(c)),False)),k) for c in itertools.product(range(0,256,17),repeat=3) for k,m in((2,lambda q:np.array([251-q[0],q[1],q[2]])),(3,lambda q:np.array([251-q[0],256-q[1],256-q[2]])))]
    for k,n in((2,"free ring, same colour numbers in the middle"),(3,"free ring, negative middle")):tot[n]+=min(z for z in fr if z[2]==k)[1]
    tot["ground only"]+=err(s,(np.full((50,50),G[0]),np.full((25,25),G[1]),np.full((25,25),G[2])))
    print("dot at row %d, column %d: ring %s, middle %s; next best %s with %.1f times the error"%(*s,N[i],N[7-i],N[r[1][1]],r[1][0]/r[0][0]))
for k,e in tot.items():print("%-46s summed squared error: brightness %6.0f, colour %6.0f"%(k,*e))
print("red is 0 in the ring at %d of 10 dots; ground red 31 of 255, so a random dot is redder in %.0f%%; green %d, ground 126; blue %d, ground 115"%(sum(C[i][0]==0 for i in ch),100*224/256,sum(C[i][1]==0 for i in ch),sum(C[i][2]==0 for i in ch)))
