"""Two soundtracks by wave, piece by piece, free speed.  python -B all_wave.py "SLOW name" side "FAST name" side START END PIECE(s of the slow one) STEP QLO QHI QSTEP [highest Hz of the fast one] [first s of the fast one] [last s] [file.npz]
Pieces of the slow one, sped up q times, over all of the fast one; both evened by their own spectrum (8 Hz). Luck: the same pieces backwards. Names: ID or any part of a file name in side-difference/list.tsv (or in SPEED/list.tsv)"""
import subprocess,numpy as np,os,sys,torch; G="cuda"; torch.cuda.set_per_process_memory_fraction(.28)
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"; L=[(r[0],r[4]) for r in (l.rstrip("\n").split("\t") for l in open(os.environ["SPEED"]+"/list.tsv" if "SPEED" in os.environ else P+"analysis/side-difference/list.tsv"))]; R=16000
def rd(s,c,ss=0,t=None):
    pan={"L":"c0","M":"c0","R":"c1","D":"c0-c1"}[c]; f=[v for k,v in L if s==k or s in v.split("/")[-1]][0]; f=f if f[0]=="/" else P+f
    return torch.tensor(np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(ss)]+(["-t",str(t)] if t else [])+["-i",f,"-map","0:a:0","-af","pan=mono|c0="+pan,"-ar",str(R),"-f","f32le","-"],capture_output=True).stdout,"f4").copy(),device=G)
def even(x,lo,hi):
    n=x.shape[-1]; X=torch.fft.rfft(x-x.mean(-1,keepdim=True)); h=max(1,int(8*n/R)); a=X.abs().double()**2; c=torch.nn.functional.pad(a.cumsum(-1),(1,0)); i=torch.arange(a.shape[-1],device=G); q=((c[...,(i+h+1).clamp(max=len(i))]-c[...,(i-h).clamp(min=0)])/(2*h+1)).sqrt().float(); q=q+.01*q.amax(-1,keepdim=True)+1e-9; f=i*R/n; X=X/q; X[...,(f<lo)|(f>hi)]=0; return torch.fft.irfft(X,n)
def run(sn,sc,fn,fc,t0,t1,W,ST,ql,qh,dq,top=4000,f0=0,f1=None):
    a=rd(sn,sc,max(0,t0-1),t1-t0+W+3); o=t0-max(0,t0-1); b=rd(fn,fc,f0,None if f1 is None else f1-f0); y=even(b,60,top); qs=torch.arange(ql,qh,dq,device=G).double(); out=[]; e=torch.nn.functional.pad(y.double().square().cumsum(0),(1,0))
    for t in np.arange(t0,t1,ST):
        best=[(0,0,0,0)]*2; allv=np.zeros((2,len(qs)))
        for i in range(0,len(qs),64):
            q=qs[i:i+64]; m=int(W*R/float(q.max())); u=(t-t0+o)*R+torch.arange(m,device=G)[None]*q[:,None]; k=u.long().clamp(8,max(8,len(a)-10)); d=(u-k); z=0; s=0
            for j in range(-7,9): w=torch.sinc(d-j)*(.5+.5*torch.cos(np.pi*(d-j)/8.5)); z=z+a[k+j]*w; 
            z=even(z.float(),60,top); N=1<<int(np.ceil(np.log2(len(y)+m))); FY=torch.fft.rfft(y,N); nr=(e[m:]-e[:-m]).clamp(min=float(e[-1])*m/len(y)*.05).sqrt().float()
            for bk in (0,1):
                zz=z.flip(1) if bk else z
                for g in range(0,len(q),8): r=torch.fft.irfft(torch.fft.rfft(zz[g:g+8],N).conj()*FY,N)[:,:len(nr)]/(nr*zz[g:g+8].norm(dim=1,keepdim=True)); v,j=r.abs().max(1); allv[bk,i+g:i+g+8]=v.cpu().numpy(); x=int(v.argmax()); best[bk]=max(best[bk],(float(v[x]),float(q[g+x]),f0+float(j[x])/R,float(torch.sign(r[x,j[x]]))))
        qb=best[0][1]; far=np.abs(qs.cpu().numpy()/qb-1)>.01; out.append((t,*best[0],best[1][0],allv[0][far].max() if far.any() else 0))
    return np.array(out)
if __name__=="__main__":
    A=sys.argv; r=run(A[1],A[2],A[3],A[4],*[float(v) for v in A[5:12]],*( [float(v) for v in A[12:15]] if len(A)>14 else []))
    if len(A)>15: np.save(A[15],r)
    print("slow s | like | speed | fast s | sign | backwards | speeds more than 1% off")
    for x in r: print("%8.3f  %.3f  %.4f  %9.4f  %+d  %.3f  %.3f"%tuple(x))
    print("over 1.5 x highest backwards (%.3f): %d of %d"%(r[:,5].max(),(r[:,1]>1.5*r[:,5].max()).sum(),len(r)))
