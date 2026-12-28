"""2a: notes found in the average of all copies, in two separate halves, and by luck. python notes.py copies.npz > notes.txt"""
import sys,numpy as np; from lib import *
S,g,p=load(sys.argv[1]); a,b=int(3.4*R),int(32.6*R); C=S[:,a:b]; A1,B1=[0,1,5],[2,3,4,6]
def tr(x): t,f,P=stft(x); return tracks(P,f,t+3.4)
def both(x,y): return [(m,n) for m in x for n in y if min(m[1],n[1])-max(m[0],n[0])>.5*max(m[1]-m[0],n[1]-n[0]) and abs(1200*np.log2(m[2]/n[2]))<=25 and abs(m[0]-n[0])<=.3 and abs(m[1]-n[1])<=.3]
def show(l): [print("  %5.1f to %5.1f s  %7.1f Hz  %4.1f dB over the noise, seen in %.0f%% of frames"%(m[0],m[1],m[2],m[3],100*m[4])) for m in l]
al=tr(avg(C,g,p,range(7))); ha=tr(avg(C,g,p,A1)); hb=tr(avg(C,g,p,B1)); print("average of all seven,",len(al)); show(al); print("half A (copies 1 2 6)"); show(ha); print("half B (copies 3 4 5 7)"); show(hb)
print("in both halves by the marks: ",len(both(ha,hb))); [print("  %.1f-%.1f %.1f Hz | %.1f-%.1f %.1f Hz"%(m[:3]+n[:3])) for m,n in both(ha,hb)]
rng=np.random.default_rng(1); c=[]
for _ in range(100):
    s=rng.integers(int(3*R),int(26*R),7); Z=np.array([np.roll(x,k) for x,k in zip(C,s)]); c.append(len(both(tr(avg(Z,g,p,A1)),tr(avg(Z,g,p,B1)))))
print("luck, copies slid at random, 100 times: notes in both halves: median %d, most %d"%(np.median(c),max(c)))
