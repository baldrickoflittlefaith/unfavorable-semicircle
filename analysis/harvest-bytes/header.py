"""Is there a file header at 0:00:00? Compares the first points with headers opened as VOX (decoder at rest: wave 0, smallest step). python header.py > header.txt (WORK)"""
from vox import *; import struct
G,A=7.5,30.; y=(np.array(P5[:4000],float)-A)/G; print("first 40 points, 12-bit units:",y[:40].round().astype(int).tolist())
n=175000000//2
def wav(data,ch=2,rate=44100): return b"RIFF"+struct.pack("<I",data+36)+b"WAVEfmt "+struct.pack("<IHHIIHH",16,1,ch,rate,rate*ch*2,ch*2,16)+b"data"+struct.pack("<I",data)
def aiff(data): return b"FORM"+struct.pack(">I",data+46)+b"AIFFCOMM"+struct.pack(">IhIh",18,2,data//4,16)+bytes.fromhex("400eac44000000000000")+b"SSND"+struct.pack(">III",data+8,0,0)
def codes(b): b=np.frombuffer(b,np.uint8); return np.stack([b>>4,b&15],1).ravel().astype(np.uint8)
R=np.random.default_rng(3)
def score(c,o): f=decode(c); u=y[o:o+len(c)]; return np.corrcoef(f,u)[0,1],np.sqrt(np.mean((f-u)**2))/40.96
for nm,b in (("WAV",wav(n-44)),("AIFF",aiff(n-54))):
    c=codes(b); s=[score(c,o) for o in range(0,1500)]; k=int(np.argmax([q[0] for q in s])); l=max(max(score(codes(R.integers(0,256,len(b),dtype=np.uint8).tobytes()),o)[0] for o in range(0,1500,1)) for _ in range(20)); print(nm,"%d points: best likeness %.2f at point %d (error %.1f%%); at point 0 %.2f; 20 random headers reach %.2f"%(len(c),s[k][0],k,s[k][1],s[0][0],l))
for st in range(2,3): c,f=search(y,sig=70,B=400,start=st,prior=3000.); print("numbers from the first frames:",numbers(c,st)[:24].tolist())
