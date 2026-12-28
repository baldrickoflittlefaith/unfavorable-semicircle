"""The rule of the silent periods.  python -B rule.py WORK     (after restore.py)   Found on the first half, tested on the second; rules in CHECKS.txt"""
import sys,numpy as np
W=sys.argv[1]; lev=np.load(W+"/level.npy"); K=len(lev); dead=np.ones(K,bool); dead[np.load(W+"/kept.npy")]=False
v=np.sort(lev); print("periods",K,"silent",dead.sum(),"; loudness 0.020 to 0.035:",int(((lev>.02)&(lev<.035)).sum()))
pos=np.flatnonzero(~dead); gap=np.diff(np.r_[-1,pos])-1      # gap[i]: silent periods just before sounding period i
# breaks: a lone sounding period with silence on both sides; followed from 531 on, one line of about 464 sounding periods after another
i=int(np.searchsorted(pos,531)); B=[i]
while i+480<len(gap)-1:
    c=np.arange(i+452,i+480); s=np.minimum(gap[c],gap[c+1])*10-np.abs(gap[c]-gap[c+1])-.5*np.abs(c-i-464); i=int(c[s.argmax()]); B.append(i)
B=np.array(B); l,r=gap[B],gap[B+1]; n=np.arange(len(B)); print("breaks",len(B),"of which with silence on both sides",int(((l>0)&(r>0)).sum()),"; first at %.1f s, last at %.1f s"%(pos[B[0]]/61,pos[B[-1]]/61))
print("silent before",l.tolist()); print("silent after",r.tolist())
d=np.diff(B); print("sounding periods from one break to the next:",dict(zip(*[x.tolist() for x in np.unique(d,return_counts=True)])),"mean %.2f spread %.2f = %.3f s of sound"%(d.mean(),d.std(),d.mean()*5/6/61))
c=np.polyfit(n,(l+r)/2,1); print("silent periods on each side = %.2f + %.4f x number of the break; correlation of the sum %.4f; spread %.2f"%(c[1],c[0],np.corrcoef(n,l+r)[0,1],((l+r)/2-np.polyval(c,n)).std()))
for a in (1,2,3,5,10): print("  spread of the place after %2d breaks: %.2f periods"%(a,(B[a:]-B[:-a]).std()))
# test: numbers from the first half only
h=len(B)//2; g=round(d[:h].mean()); c=np.polyfit(n[:h],(l+r)[:h]/2,1); hits=tot=pred=0; exact=0
for j in range(h+1,len(B)):
    b=B[j-1]+g; q=int(round(np.polyval(c,j))); real=set(range(pos[B[j]]-l[j],pos[B[j]]))|set(range(pos[B[j]]+1,pos[B[j]]+r[j]+1)); p0=pos[b]; w=set(range(p0-q,p0+q+1))-{p0}; hits+=len(real&w); tot+=len(real); pred+=len(w); exact+=b==B[j]
print("second half, breaks foretold from the one before, by raw place of the foretold sounding period: silent periods found %d of %d (%.2f), right %.2f; burst exact %d of %d"%(hits,tot,hits/tot,hits/pred,exact,len(B)-h-1))
# better: raw place = last burst + right half + sounding + singles + left half
H=T=Q=E1=E3=0; S0=np.mean([ (gap[B[j]+2:B[j+1]]).sum() for j in range(h-1)]); fr=0
for j in range(h+1,len(B)):
    q=int(round(np.polyval(c,j))); q0=int(round(np.polyval(c,j-1))); p0=int(round(pos[B[j-1]]+q0+g+S0+q)); a=pos[B[j]]; real=set(range(a-l[j],a))|set(range(a+1,a+r[j]+1)); w=set(range(p0-q,p0+q+1))-{p0}; H+=len(real&w); T+=len(real); Q+=len(w); E1+=abs(p0-a)<=1; E3+=abs(p0-a)<=3
print("  the same with the mean number of single silent periods (%.1f a line): found %.3f, right %.3f; burst within 1 period %d, within 3 %d of %d"%(S0,H/T,H/Q,E1,E3,len(B)-h-1))
p=pos[B[h]]; n0=h; dev=[]
for j in range(h+1,len(B)): p+=np.polyval(c,j-1)+g+S0+np.polyval(c,j); dev.append(pos[B[j]]-p)
print("  run on freely from the middle of the video: off by",np.round(dev[::12],1).tolist(),"periods")
# single silent periods
g2=gap.copy(); 
for b in B: g2[b-3:b+5]=0
u=np.flatnonzero(g2>0); u=u[u>60]; quiet=(pos[u]>52480)&(pos[u]<53020); u=u[~quiet]; print("single silences between the breaks:",len(u),"places,",int(g2[u].sum()),"periods; lengths",dict(zip(*[x.tolist() for x in np.unique(g2[u],return_counts=True)])))
t=np.diff(u); ok=t<35; print("sounding periods between them: middle %.0f, middle 80%% %s"%(np.median(t),np.percentile(t,[10,90])),"; counts 1..40:",np.bincount(np.minimum(t,41),minlength=42)[1:41].tolist())
main=(t>=17)&(t<=30); a,b=t[:-1],t[1:]; m=main[:-1]&main[1:]; print("neighbouring distances, likeness %.3f (a strict beat with jitter: -0.5; each drawn anew: 0) from %d pairs"%(np.corrcoef(a[m],b[m])[0,1],m.sum())); m=(a<17)&(b<17); s=a+b; k=(a<17); print("after a distance under 17 the next is under 17 in %.2f; under 17 at all %.2f; the two together: middle %.0f"%((b[k]<17).mean(),(t<17).mean(),np.median(s[k])))
half=u<len(gap)/2; tr=np.diff(u[half]); f=np.bincount(np.minimum(tr,60),minlength=61).astype(float); hz=f/np.maximum(f[::-1].cumsum()[::-1],1); best=int(hz[:31].argmax()); te=np.diff(u[~half]); print("best single guess from the first half: next silence after",np.bincount(tr).argmax(),"periods; right in the second half in %.3f"%((te==np.bincount(tr).argmax()).mean()),"; within 2: %.3f"%((abs(te-np.bincount(tr).argmax())<=2).mean()))
for nm,z in (("sounding",u),("all",pos[u])):
    y=np.zeros(z.max()+1); y[z]=1; hh=len(y)//2; F=[np.abs(np.fft.rfft(q-q.mean(),1<<18))**2 for q in (y[:hh],y[hh:])]; F=[q/np.median(q)*.693 for q in F]; lo=int((1<<18)/60); j=lo+int(F[0][lo:].argmax()); print("steadiest beat of the singles, counted in %s periods, first half: every %.4f, strength %.1f; there in the second half %.1f (its own best %.1f)"%(nm,(1<<18)/j,F[0][j],F[1][j-2:j+3].max(),F[1][lo:].max()))
np.save(W+"/B.npy",np.c_[B,pos[B],l,r]); np.save(W+"/u.npy",u)
