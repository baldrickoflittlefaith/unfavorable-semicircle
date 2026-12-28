"""Which of its 100 pieces does each DEPTH clip play?  As analysis/depth/sounds.py at its limit of 0.9, at 4,000 samples a second and with spectra kept, which is much faster.
Pieces are numbered in the order of first use, as on the page.  Use: python3 -B depth_labels.py VIDEO LONG_CLIPS.npz OUT.npz"""
import sys,subprocess,numpy as np; from scipy.fft import rfft,irfft
R=4000; A,M,T=int(.16*R),int(.15*R),int(1.8*R); N=T+2*M
raw=subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",sys.argv[1],"-vn","-af","pan=mono|c0=.5*c0+.5*c1","-ar",str(R),"-f","s16le","-"],stdout=subprocess.PIPE).stdout
a=np.frombuffer(raw,np.int16).astype(np.float32); st=(np.load(sys.argv[2])["start"]*R/30).astype(int); n=len(st); a=np.r_[a,np.zeros(N,np.float32)]
X=np.stack([a[s+A:s+A+N] for s in st]); quiet=np.sqrt((X**2).mean(1))<30; L=2**int(np.ceil(np.log2(N+T))); c=np.cumsum(np.c_[np.zeros(n),X.astype(float)**2],1); E=np.sqrt(np.maximum(c[:,T:T+2*M+1]-c[:,:2*M+1],1)).astype(np.float32); F=rfft(X,L,axis=1).astype(np.complex64)
lab=np.full(n,-1); left=np.flatnonzero(~quiet); k=0; near=[]
while len(left):
    m=X[left[0],M:M+T]; f=np.conj(rfft(m,L)).astype(np.complex64); r=np.concatenate([(irfft(F[y]*f,L,axis=1)[:,:2*M+1]/(np.linalg.norm(m)*E[y])).max(1) for y in np.array_split(left,len(left)//500+1)]); h=r>=.9; lab[left[h]]=k; k+=1; near+=r[(r>.6)&(r<.97)].tolist(); left=left[~h]
u=np.bincount(lab[lab>=0]); keep=np.flatnonzero(u>=40); print("clips in groups under 40, near silence:",int(u[u<40].sum())); lab=np.array([np.searchsorted(keep,x) if x>=0 and u[x]>=40 else -1 for x in lab]); k=len(keep)
print("clips",n,"silent",int(quiet.sum()),"pieces",k,"| likeness between 0.6 and 0.97:",len(near),"| fewest and most uses",np.bincount(lab[lab>=0]).min(),np.bincount(lab[lab>=0]).max()); np.savez_compressed(sys.argv[3],label=lab)
