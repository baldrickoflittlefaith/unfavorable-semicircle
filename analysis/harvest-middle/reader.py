"""Learns the code of the slowed layer from the second tone recording (torch, under 3 GB), then reads the whole layer: read.npy, one value per 1/625 s. Run in WORK; HM = work folder of analysis/harvest-map (avg_*.npz)."""
import numpy as np,torch,time; from scipy.signal import resample_poly; from points import vals; import os,sys
torch.cuda.set_per_process_memory_fraction(.15); D="cuda"; torch.set_num_threads(2)
# all frames, slot 0 = same place in the frame; after the slip one point earlier
OFF=lambda t: 0 if t<24490 else -1
def fr(t,d):
    a=t*5000+OFF(t); V=vals(a/5000,d)/128+128; return (((V-5.5)/.96)[:len(V)//8*8].reshape(-1,8)/255).astype(np.float32)
def truth(k): z=np.load(os.environ["HM"]+"/avg_%s.npz"%k); s=z["avg"].astype(float); n=z["n"]; e=np.flatnonzero(n>0)[-1]+1; return resample_poly(np.nan_to_num(s[:e]),5,1)
S={"late":truth("late"),"early":truth("early")}
BASE=-13528832      # value index = t*625 + BASE  (late)
H=4
def win(F): P=np.pad(F,((H,H),(0,0)),mode="edge"); return np.lib.stride_tricks.sliding_window_view(P,2*H+1,axis=0).transpose(0,2,1).reshape(len(F),-1)
if __name__=="__main__":
    mu,sd=13000.,12000.; tr=[(t,200) for t in list(range(24600,27000,200))+list(range(28000,30000,200))+list(range(31200,33400,200))]
    X=[];Y=[]
    for t,d in tr: F=fr(t,d); i=t*625+BASE; y=S["late"][i:i+len(F)]; X.append(torch.tensor(win(F).copy())); Y.append(torch.tensor((y-mu)/sd,dtype=torch.float32))
    X=torch.cat(X).to(D);Y=torch.cat(Y).to(D); print(X.shape)
    net=torch.nn.Sequential(torch.nn.Linear(X.shape[1],256),torch.nn.GELU(),torch.nn.Linear(256,256),torch.nn.GELU(),torch.nn.Linear(256,128),torch.nn.GELU(),torch.nn.Linear(128,1)).to(D); o=torch.optim.AdamW(net.parameters(),2e-3); ep=12; bs=8192; sc=torch.optim.lr_scheduler.OneCycleLR(o,4e-3,total_steps=ep*(len(X)//bs+1)); t0=time.time()
    for e in range(ep):
        p=torch.randperm(len(X),device=D); L=0
        for i in range(0,len(X),bs): j=p[i:i+bs]; l=((net(X[j])[:,0]-Y[j])**2).mean(); o.zero_grad(); l.backward(); o.step(); sc.step(); L+=float(l)*len(j)
        print(e,"%.4f %.0fs"%(L/len(X),time.time()-t0),flush=True)
    torch.save(net.state_dict(),"net.pt")
    def rd(t,d): 
        with torch.no_grad(): return net(torch.tensor(win(fr(t,d)).copy()).to(D))[:,0].cpu().numpy()*sd+mu
    for t in (27100,27500,30300,30800): r=rd(t,200); i=t*625+BASE; print("held-out late",t,"r %.3f moved 1 s %.3f"%(np.corrcoef(r,S["late"][i:i+len(r)])[0,1],np.corrcoef(r,S["late"][i-44100:i-44100+len(r)])[0,1]))
    out=np.concatenate([rd(t,200) for t in range(0,35000,200)]).astype(np.float32); np.save("read.npy",out); print(len(out))
