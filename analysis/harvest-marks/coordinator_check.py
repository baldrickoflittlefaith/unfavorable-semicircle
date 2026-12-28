"""Third check, by the coordinator, from the colour files only.   python3 -B analysis/harvest-marks/coordinator_check.py > analysis/harvest-marks/coordinator_check.txt
Marks, written first. 1: HARVEST's last row, turned and swapped, equals row 1 in 95% or more. 2: JALVINSACH, frames in rows of 1,000: for each row the 700 marks are slid over the WHOLE row (1,000 places, round the end), not only near the start; in 20 or more of rows 1 to 28 the best place lies within 25 of the start, where luck puts 5%.
3: the row length is not assumed: the best places in the unbroken line of frames 1,000 to 29,000 are listed and their distances counted."""
import numpy as np,glob
f=lambda p:np.fromfile(glob.glob(p,recursive=True)[0],np.uint8).reshape(-1,3).astype(int)
h=np.concatenate([np.fromfile(x,np.uint8) for x in sorted(glob.glob('viewer/composites/**/harvest*.rgb',recursive=True))]).reshape(-1,3).astype(int); print('HARVEST frames',len(h))
ph=min(range(15),key=lambda p:np.abs(h[p+15:300000:15]-h[p+14:299999:15]).mean()); keep=np.ones(len(h),bool); keep[ph::15]=False; print('every 15th frame is a repeat, first at',ph,'; mean difference from the frame before %.2f, at other places %.2f'%(np.abs(h[ph+15::15]-h[ph+14:-1:15][:len(h[ph+15::15])]).mean(),np.abs(h[1:]-h[:-1]).mean())); h=h[keep]; print('frames left',len(h))
a=h[:700].min(1)>128; b=h[-700:]; print('row 1: white',a.sum())
best=[(sum((h[k:k+700].max(1)>45)==~a[::-1])/700,k) for k in range(len(h)-760,len(h)-699)]; best.sort(reverse=True); print('1. last row turned and swapped: agreement, first frame (of',len(h),'):',[(round(x,4),k) for x,k in best[:3]])
j=f('viewer/composites/**/jalvinsach*.rgb'); print('JALVINSACH frames',len(j)); s=j.max(1)-j.min(1); lit=(s>60)
print('share of coloured frames in rows 1 to 28: %.3f'%lit[1000:29000].mean())
m=a.astype(float)
near=0; P=[]
for r in range(1,46):
    x=lit[r*1000-100:r*1000+1700].astype(float); n=np.array([ (x[k:k+700]*m).sum()/max(1,x[k:k+700].sum()) for k in range(0,1001)]); k=int(n.argmin()); P.append((r,k-100,round(float(n[k]),3),round(float(np.median(n)),3))); near+=(r<29 and abs(k-100)<=25)
print('2. row, best place against its start, share of dots on white marks there, at a typical place:'); print(P); print('rows 1 to 28 with the best place within 25 of the start:',near,'of 28')
x=lit[1000:29000].astype(float); L=len(x)-700; q=np.array([(x[k:k+700]*m).sum()/x[k:k+700].sum() for k in range(L)]); T=[]; z=q.copy()
for _ in range(30):
    k=int(z.argmin()); T.append(k); z[max(0,k-200):k+200]=9
T.sort(); print('3. the 30 best places in one unbroken line, distances:',[b-a for a,b in zip(T,T[1:])])
rng=np.random.default_rng(1); print('mirrored marks, lowest share anywhere: %.3f; true marks: %.3f'%(min((x[k:k+700]*m[::-1]).sum()/x[k:k+700].sum() for k in range(L)),q.min()))

# Added after a first run that had left HARVEST's repeated frames in, so that the marks were out of step (nothing passed: 10 of 28). Also added: does the picture run across column 500 at a width of 1,000?
g=j[:250000].reshape(250,1000,3).max(2)>150; c=g[40:].mean(0); pat=c-np.convolve(c,np.ones(41)/41,'same')
def co(x,y): return np.corrcoef(x,y)[0,1]
R=g[40:].astype(float)
def nb(k,d=12):  # likeness of the density of dots left and right of a cut, over blocks of 10 rows
    A=R[:,k-d:k].reshape(21,10,d).mean((1,2)); B=R[:,k:k+d].reshape(21,10,d).mean((1,2)); return abs(A-B).mean()
J=[nb(k) for k in range(20,980)]; print('step in density at column 500: %.4f; share of all columns with a smaller step: %.2f; at the outer edge (column 999 to 0 of the next row): %.4f, share smaller %.2f'%(nb(500),np.mean(np.array(J)<nb(500)),abs(R[:-1,-12:][:200].reshape(20,10,12).mean((1,2))-R[1:,:12][:200].reshape(20,10,12).mean((1,2))).mean(),np.mean(np.array(J)<abs(R[:-1,-12:][:200].reshape(20,10,12).mean((1,2))-R[1:,:12][:200].reshape(20,10,12).mean((1,2))).mean())))
s=np.abs(np.fft.rfft(pat[290:490])); s2=np.abs(np.fft.rfft(pat[500:590],200)); print('stripes: strongest period left of 500 (columns 290 to 489): %.2f, right of it (500 to 589): %.2f'%(200/(5+s[5:].argmax()),200/(5+s2[5:].argmax())))
