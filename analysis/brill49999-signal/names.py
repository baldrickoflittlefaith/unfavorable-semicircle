import numpy as np, sys
S=__import__("os").environ["B49999"]+"/"
NM="None Package Class BoolProperty ObjectProperty StructProperty ArrayProperty ByteProperty IntProperty FloatProperty NameProperty StrProperty /Script/Engine /Script/CoreUObject StaticMeshComponent SceneComponent BlueprintGeneratedClass RelativeLocation RelativeRotation StaticMesh DefaultSceneRoot Function SimpleConstructionScript K2Node_CallFunction".split()
def pat(s): b=s.encode()+b"\0"; return np.frombuffer(len(b).to_bytes(4,"little")+b,"u1").astype(float)
def ncc(v,p):
    n=len(p); q=p-p.mean(); m=1<<int(np.ceil(np.log2(len(v)+n))); c=np.fft.irfft(np.fft.rfft(v,m)*np.conj(np.fft.rfft(q,m)),m)[:len(v)-n+1]
    cs=np.r_[0,np.cumsum(v)]; c2=np.r_[0,np.cumsum(v*v)]; s=c2[n:]-c2[:-n]-(cs[n:]-cs[:-n])**2/n; g=c/(q@q); r=c/np.sqrt(np.maximum(s,1e-6)*(q@q)); r[(g<.4)|(g>1.6)]=0; return r
def search(v,where,label):
    rng=np.random.default_rng(0); h=0
    for s in NM:
        p=pat(s); r=ncc(v,p); i=int(r.argmax()); c=[]
        for _ in range(40):
            q=p.copy(); k=np.arange(4,len(p)-1); q[k]=q[rng.permutation(k)]; c.append(ncc(v,q).max())
        hit=r[i]>=.8 and r[i]>max(c); h+=hit; print(label,"%-26s best %.3f at %8.3f s, shuffled max %.3f %s"%(s,r[i],where(i),max(c),"HIT" if hit else ""),flush=True)
    print(label,"hits",h,"of",len(NM))
if __name__=="__main__":
    v=np.load(S+"stream.npy"); n0=int(np.load(S+"stream_n0.npy")); f=int(np.load(S+"first.npy"))-5.25
    search(v,lambda i:(i+n0+f)/2400,"forwards"); search(v[::-1].copy(),lambda i:(len(v)-1-i+n0+f)/2400,"backwards")
