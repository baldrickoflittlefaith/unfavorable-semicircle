from coder import *; "Which copy is the WAV, which Vorbis quality is nearest BRINE's, and the model of the AAC. ORDER=... PYTHON -B cq.py WORK > cq.txt"
W=pathlib.Path(sys.argv[1]); w=wav(); m=mp4(0); n=min(w.shape[1],m.shape[1]); print("WAV against MP4, 1 s to the end: largest difference",np.abs(w[:,R:n]-m[:,R:n]).max(),"= 16-bit steps",np.abs(w[:,R:n]-m[:,R:n]).max()*32768, "; largest where the MP4 stays under full scale",np.abs(w[:,R:n]-m[:,R:n])[np.abs(m[:,R:n])<.9999].max()*32768,"steps")
f=lambda L,Q: (lambda l,r:[db(((r[:,a:b]-((l[:,a:b]*r[:,a:b]).sum()/(l[:,a:b]**2).sum())*l[:,a:b])**2).sum()/(l[:,a:b]**2).sum()) for a,b in ((2,14),(14,37),(37,79))])(mdct(L),mdct(Q))
for k in (0,1,8): x=webm(k)[:,40*R:80*R]; print("BRINE",k,"WebM left over in hiss, dB under left, 40-300, 300-800, 800-1700:",np.round(f(*x),1))
for src,nm in ((webm(1)[0],"WebM's left"),(mp4(1)[0],"MP4's left")):
    L=src[40*R:80*R].astype("f8")
    for q in (0,1,2,3,4,6): y=vorbis(L,L*(1/1.6705-G3),q,W/"t.ogg"); print(nm,"own Vorbis q",q,np.round(f(*y),1))
T=learn()
for b in (2,5,9,13,17): print("band",SFB[b]*21.5,"lock by level",dict(zip(T[b][0][::3].astype(int).tolist(),T[b][1][::3].round(2).tolist())),"error",np.round(db(T[b][2][::4]),0))
