"T3: ringed dots in BRILL B and in other videos. Run from the project folder."
import subprocess,numpy as np,glob,random,os
def frame(f,n):
    b=subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:v:0","-frames:v",str(n),"-pix_fmt","yuv420p","-fps_mode","passthrough","-f","rawvideo","-"],stdout=subprocess.PIPE).stdout
    k=len(b)//3750
    if not k:return None
    a=np.median(np.frombuffer(b,np.uint8)[:k*3750].reshape(k,3750),0);return a[:2500].reshape(50,50),a[2500:3125].reshape(25,25),a[3125:].reshape(25,25)
def find(Y):
    g=np.median(Y);o=[]
    for y in range(1,49):
        for x in range(1,49):
            q=Y[y-1:y+2,x-1:x+2].ravel();r=np.delete(q,4);m=np.median(r)
            if np.abs(r-m).max()<=12 and abs(m-g)>=20 and abs(q[4]-m)>=40 and (q[4]-g)*(m-g)<=0:o.append((y,x,q[4],r.mean()))
    return o
Y,U,V=frame("one-offs/first-channel/♐BRILL B-mfcsGt2BZs8.mp4",1500);g=(np.median(U),np.median(V));neg=[];same=[]
print("BRILL B ground: brightness %d, colour numbers %d %d"%(np.median(Y),*g))
for y,x,c,r in find(Y):
    by,bx=y//2,x//2;ny=by+(1 if y%2 else -1);nx=bx+(1 if x%2 else -1);oy=by-(1 if y%2==0 else -1);ox=bx-(1 if x%2==0 else -1)
    # the middle's square takes the pixel and its partner; the other ring pixels lie one square away on the opposite side
    oy=by-1 if y%2==0 else by+1;ox=bx-1 if x%2==0 else bx+1
    t="row %d column %d: middle %d, ring %.1f, sum %.1f;"%(y,x,c,r,c+r)
    for n,C,b in(("U",U,g[0]),("V",V,g[1])):
        ring=[2*C[i,j]-b for i,j in((oy,bx),(by,ox)) if 0<=i<25 and 0<=j<25];ring=np.mean(ring);mid=4*C[by,bx]-3*ring
        t+=" %s ring %.0f middle %.0f (negative %.0f)"%(n,ring,mid,256-ring);neg.append(abs(mid-(256-ring)));same.append(abs(mid-ring))
    print(t)
print("median miss: from the negative %.1f, from the ring's own colour %.1f; summed %.0f and %.0f"%(np.median(neg),np.median(same),sum(neg),sum(same)))
A="archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/";R=random.Random(5)
G={"BRILL":("archive-org/first-channel-clips/brill/*.mp4",200),"original series":("archive-org/first-channel-clips/original/*.mp4",200)};G.update({s:(A+s+" series/*.mp4",100) for s in("CAB","EL","LEE","MUL","NIL","RIA")});G["single videos"]=("one-offs/*/*.*",999)
for s,(p,n) in G.items():
    F=sorted(glob.glob(p));F=R.sample(F,min(n,len(F)));z=[];k=0
    for f in F:
        if s=="single videos":
            w=subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip()
            if not w.startswith("50,50"):continue
        a=frame(f,1)
        if a is None:continue
        k+=1;o=find(a[0])
        if o:z.append((os.path.basename(f)[:22],[(y,x,int(c),int(r)) for y,x,c,r in o][:9]))
    print(s,"%d looked at, %d with a ringed dot, %d with two or more"%(k,len(z),sum(len(q)>1 for _,q in z)),z[:6])
