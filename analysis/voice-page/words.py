"""The clips the voice uses to spell in long videos: when each comes, its likeness to the full reading, and the likeness of the best wrong character.
Run from the project folder: nice python3 -B analysis/voice-page/words.py analysis/hunt/kept/speech DELOCK REDLOC MAX_TEND vYet LOCK-P5 ZUFCHO > analysis/voice-page/words.txt   (needs numpy)
Reads saved results of analysis/speech/long.py. "raw" is the plain sound, "white" has loud pitches evened out. M mix, L left, R right, D left minus right. A line can also hold weak wrong hits."""
import sys,glob; import os,numpy as np; AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; R=sys.argv[1]
rx=sys.argv[2:]
for f in sorted(glob.glob(R+"/out/*.npz")):
    nm=os.path.basename(f)[:-4]
    if rx and not any(r in nm for r in rx): continue
    z=np.load(f); P=z["ch"]; 
    for w in(0,1):
        for c in range(4):
            q=P[(P[:,0]==w)&(P[:,1]==c)]; q=q[(q[:,4]>(.45 if w==0 else .4))&(q[:,2]<48)]; q=q[np.argsort(q[:,2])]
            if len(q): print(nm[:30],"raw" if w==0 else "white","MLRD"[c],len(q)," ".join("%s@%.2f(%.2f/%.2f)"%(AL[int(p[3])],p[2],p[4],p[5]) for p in q[:40]))
