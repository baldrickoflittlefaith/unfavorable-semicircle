"""The tiny text in HARVEST and GOLDEN again, with HARVEST 700 wide and GOLDEN's second picture left out.  Functions, fonts, seed and other sentences of analysis/pictures-study/textfit.py.
Run from the project folder:  python3 -B analysis/colour-text/tiny_text.py FONT..."""
import re, sys, numpy as np
src=open("analysis/pictures-study/textfit.py").read(); sys.path.insert(0,"analysis/pictures-study"); fonts=sys.argv[1:]
head,main=src.split('if __name__ == "__main__":\n'); O="viewer/composites/one-offs"; exec(head.replace("os.path.dirname(os.path.abspath(__file__))",'"analysis/pictures-study"'))
exec("\n".join(l[4:] for l in main.split("\n") if not l.strip().startswith("O, fonts")).split("h = load(")[0])       # word lists and control()
say=re.search(r'say = "(.*)"',main)[1]
H=load([O+"/harvest.rgb"]).reshape(700,750,3); G=load([O+"/golden.rgb"]).reshape(769,769,3); cols=np.arange(405,745); keep=cols%15!=8
h=(H[288:298,405:745].max(-1)>40).astype(np.float32); g=G[362:370,384:]; b=(g.max(-1)>15)&~((g[...,0]>100)&(g[...,1]<20)); b=b[:,:357].astype(np.float32)
y,x=np.mgrid[362:370,384:741]; grid=(y%2==1)&(x%2==1); w=np.where(grid,np.nan,b).reshape(8,7,51); second=np.where(grid,b,np.nan).reshape(8,7,51)
print("GOLDEN: %d of %d places belong to the second picture; each of the 8 x 51 places of one sentence keeps %d to %d of 7 copies"%(grid.sum(),grid.size,np.isfinite(w).sum(1).min(),np.isfinite(w).sum(1).max()))
print("   lit: first picture %.3f of its places in rows with both, second %.3f"%(np.nanmean(w[1::2]),np.nanmean(second[1::2])))
def run(name,obs,s,up,cyc,N):
    global rng
    t=best(obs,s,fonts,cyc); c=[]
    for _ in range(N):
        q=control(s); q=q.upper()+" " if up else q[:1].upper()+q[1:]; c.append(best(obs,q,fonts,cyc)[0])
    c=np.array(c); print(name,"| width",obs.shape[1],"| sentence %.3f"%t[0],t[1:],"| others: mean %.3f, spread %.3f, best %.3f | better than the sentence: %d of %d"%(c.mean(),c.std(),c.max(),(c>=t[0]).sum(),N),flush=True)
rng=np.random.default_rng(1); run("HARVEST as before",h,say,False,False,60); run("GOLDEN as before",b.reshape(8,7,51).mean(1),"THERE IS ALWAYS MORE ",True,True,150)
rng=np.random.default_rng(1); run("HARVEST, 50 copied columns out",h[:,keep],say,False,False,60); run("GOLDEN, second picture out",np.nanmean(w,1).astype(np.float32),"THERE IS ALWAYS MORE ",True,True,150)
