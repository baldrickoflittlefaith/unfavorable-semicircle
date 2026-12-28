"""1d. Contact sheets and a film. python3 -B figures.py FORM2.npy TMP     -> set-a.png, set-b.png, set-c.png, set-d.png, set-c.gif (made into set-c.mp4 with ffmpeg, then removed). One number per block: the main direction of its 16 samples (A: likeness from picture to picture). Averages of 5 pictures, contrast stretched, nothing drawn in."""
import sys; from common import *; import scipy.ndimage as nd; T=sys.argv[2]
F2=ImageFont.truetype("/usr/share/fonts/noto/NotoSans-Regular.ttf",16) if __import__("os").path.exists("/usr/share/fonts/noto/NotoSans-Regular.ttf") else ImageFont.load_default(20)
def main(Q,sgn=1): M=Q.mean(0); m=M-M.mean((0,1)); v=np.linalg.svd(m.reshape(-1,16),full_matrices=False)[2][0]; return (Q-M.mean((0,1)))@v
for n,s0,k,L,row,h in (("C",29815552,47,131072,2048,64),("D",37154192,51,32768,1024,32)):     # first rows set by eye, see CHECKS.txt
    kk=k; Q=white(s0,s0+kk*L).reshape(kk,h,row//16,16); P=main(Q); P=P if P[:,:h//4].mean()>P[:,h//2:].mean() else -P; np.save(T+"/P%s.npy"%n,P)
    G=np.array([P[i:i+5].mean(0) for i in range(0,kk-4,1)]); lo,hi=np.percentile(G,(1,99)); z=(4,4) if n=="C" else (8,8); t=lambda a:np.kron(np.clip((a-lo)/(hi-lo)*255,0,255),np.ones(z)).astype(np.uint8)
    it=[("pictures %d to %d"%(i+1,i+5),t(G[i])) for i in range(0,len(G),5)][:9]; sheet(it,3,"set-%s.png"%n.lower())
    if n=="C":
        ring=np.r_[P,P[:4]]; fr=[]
        for i in range(kk):
            a=np.kron(np.clip((ring[i:i+5].mean(0)-lo)/(hi-lo)*255,0,255),np.ones((4,4))).astype(np.uint8); im=Image.new("L",(512,282),0); im.paste(Image.fromarray(a),(0,0)); ImageDraw.Draw(im).text((6,258),"Our reconstruction from FORM 2's sound, 5 pictures averaged",fill=230,font=F2); fr.append(im.quantize(16))
        fr[0].save("set-c.gif",save_all=True,append_images=fr[1:],duration=100,loop=0,optimize=True)
B=np.asarray(x[EB-46*131072-512:EB-512],float).reshape(46,128,128,8).mean(3); sheet([("picture %d"%(i+1),g(B[i],(2,2))) for i in range(0,46,4)],6,"set-b.png")
Q=np.load(T+"/A.npy"); c=(Q[1:]*Q[:-1]); it=[]
for a,b in ((0,33),(0,11),(11,22),(22,33)): m=c[a:b].mean(0).reshape(128,256,8).mean(2); it.append(("A: likeness of neighbors, pictures %d to %d"%(a+1,b+1),g(nd.gaussian_filter(m,(.7,1.4)),(3,2) ,1,99)))
sheet(it,2,"set-a.png")
