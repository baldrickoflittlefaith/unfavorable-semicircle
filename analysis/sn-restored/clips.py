"""The two passages as posted, then restored, quiet and faded. python -B clips.py"""
from lib import *
for k,c,t,nm in ((5,1,61.6,"brother5-right-1m02"),(4,1,38.7,"brother4-right-0m39")):
    x=decode(path(k))[c][int((t-.5)*SR):int((t+9.5)*SR)].astype(np.float32); y=restore(x,fs=SR); f=np.minimum(1,np.minimum(np.arange(9*SR),np.arange(9*SR)[::-1])/(.15*SR)); o=[]
    for z in (x,y): z=z[SR//2:SR//2+9*SR]; z=np.clip(z/z.std()*10**(-26/20),-.7,.7)*f; o+=[z,np.zeros(int(.7*SR))]
    p=H_/f"{nm}-posted-then-restored.mp3"; subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-metadata","title=⊕BROTHER %d, right side, from %s: as posted, then with the filter undone (made by this project)"%(k,nm[-4:].replace("m",":")),"-c:a","libmp3lame","-q:a","3",str(p)],input=np.concatenate(o[:-1]).astype(np.float32).tobytes(),check=True); print(p.name,p.stat().st_size)
