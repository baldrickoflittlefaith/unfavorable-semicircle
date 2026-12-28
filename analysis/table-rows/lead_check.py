"""lead_check.py BELT20 : a second program for the table in ⊕BELT 20, straight from the video, written without the first one's code.
Rows of 5.2625 ms from 274.46 to 275.21 s, 34 two-byte numbers a row (left channel). In the list of contents of an Unreal package each entry is 68 bytes:
class, parent, outer (4 bytes each), name (8), flags (4), SIZE (4), POSITION (4), ... So the low half of the position stands exactly two numbers after the low half of the size,
and position(next row) = position + size, in whole turns of 65,536. Said before running: of all 34 x 34 pairs of columns (size, position) the rule is best at one pair
with position = size + 2 columns, at least twice as even as every pair that is not next to it, and vanishes when rows are read upwards or shuffled."""
import subprocess,sys,numpy as np
r=np.random.default_rng(3); SR=48000
def snd(ch): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss","274.0","-t","2","-i",sys.argv[1],"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,"f4").reshape(-1,2)[:,ch].astype("f8")
x=snd(0); t=np.arange(len(x))/SR
def table(row,start=.46,n=141,sub=4): return np.interp(start+(np.arange(n)[:,None]+np.arange(34*sub)[None]/(34*sub))*row,t,x)
# row length: the one at which neighbouring rows are most alike
L=np.arange(5.2,5.33,.0005)/1000; q=[np.corrcoef(table(l)[:-1].ravel(),table(l)[1:].ravel())[0,1] for l in L]; row=L[int(np.argmax(q))]; print("row length %.4f ms, likeness of neighbouring rows %.3f"%(row*1000,max(q)))
V=table(row); m=V.shape[1]
def even(A,g):                                  # A rows x places, height 1 = half a turn; for every pair (size a, position b): evenness of the step
    z=np.exp(1j*np.pi*g*A); up=(z[1:]*z[:-1].conj()); s=z[:-1].conj(); return np.abs(s.T@up)/len(up)
G=np.arange(.6,1.61,.05)
def base(A,g): return np.abs((np.exp(1j*np.pi*g*(A[1:]-A[:-1]))).mean(0))
def run(A):
    b=(0,)
    for g in G:
        E=even(A,g)-base(A,g)[None]             # what the size adds to the position being steady by itself
        i=np.unravel_index(E.argmax(),E.shape); b=max(b,(E[i],g,i[0]/4,i[1]/4,even(A,g)[i],base(A,g)[i[1]]))
    return b
b=run(V); print("best of all pairs: gain %.2f at scale %.2f, size column %.2f, position column %.2f (difference %.2f); evenness %.2f, without the size %.2f"%(b[0],b[1],b[2],b[3],(b[3]-b[2])%34,b[4],b[5]))
E=even(V,b[1])-base(V,b[1])[None]; i,j=int(b[2]*4),int(b[3]*4); D=lambda a,c:np.minimum(abs(a-c),m-abs(a-c)); I,J=np.indices(E.shape); far=(D(I,i)>4)|(D(J,j)>4); print("best pair more than one column away: %.2f"%E[far].max())
print("rows read upwards: %.2f | rows shuffled, best of all pairs, 60 times: highest %.2f"%(run(V[::-1])[0],max(run(V[r.permutation(len(V))])[0] for _ in range(60))))
for ro in (.99,1.01): print("row length x%.2f: %.2f"%(ro,run(table(row*ro))[0]))
d=np.angle(np.exp(1j*np.pi*b[1]*(V[1:,j]-V[:-1,j]-V[:-1,i])))/2/np.pi; print("rows within 0.1 of a turn of the rule: %d of %d"%((abs(d)<.1).sum(),len(d)))
print("""
SECOND FORM, after the first. The scale was limited to 0.6 to 1.6, as for a sound at full loudness, and the best value lay at that limit. The largest and smallest height in this stretch
give the scale instead: the low half of a position takes all values, so its range is one whole turn. The scale is taken from the range alone, not from the rule.""")
lo,hi=np.percentile(V[:,::1],[.2,99.8]); print("range of all heights in the table: %.3f to %.3f"%(lo,hi))
spread=np.percentile(V,97,0)-np.percentile(V,3,0); c=int(spread.argmax()); w=spread[c]/.94; g0=2/w; print("widest column %.2f, range %.3f, so one turn is %.3f and the scale %.2f"%(c/4,spread[c],w,g0)); G=g0*np.array([.85,.9,.95,1,1.05,1.1,1.15])
b=run(V); i,j=int(b[2]*4),int(b[3]*4); E=even(V,b[1])-base(V,b[1])[None]; far=(D(I,i)>4)|(D(J,j)>4)
print("best of all pairs: gain %.2f at scale %.2f, size column %.2f, position column %.2f (difference %.2f); evenness %.2f, without the size %.2f"%(b[0],b[1],b[2],b[3],(b[3]-b[2])%34,b[4],b[5]))
print("best pair more than one column away: %.2f | upwards, best of all pairs: %.2f | rows shuffled, best of all pairs, 60 times: highest %.2f"%(E[far].max(),run(V[::-1])[0],max(run(V[r.permutation(len(V))])[0] for _ in range(60))))
for ro in (.99,1.01): print("row length x%.2f: %.2f"%(ro,run(table(row*ro))[0]))
d=np.angle(np.exp(1j*np.pi*b[1]*(V[1:,j]-V[:-1,j]-V[:-1,i])-1j*np.angle(np.mean(np.exp(1j*np.pi*b[1]*(V[1:,j]-V[:-1,j]-V[:-1,i]))))))/2/np.pi; print("rows within 0.1 of a turn of the rule: %d of %d, by chance %d"%((abs(d)<.1).sum(),len(d),len(d)*.2))
