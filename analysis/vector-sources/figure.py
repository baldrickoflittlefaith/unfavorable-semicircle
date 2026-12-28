"""The figure.  PYTHON figure.py WORK SO"""
from search import *; import re, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
F=pickle.load(open(W+"/found.pkl","rb")); BG,TX,MU="#0c0c0c","#e8e8e6","#a9a9a5"; A,B,G=np.array([57,135,229])/255,np.array([230,140,40])/255,np.array([225,225,220])/255; plt.rcParams.update({"font.size":11,"text.color":TX,"axes.labelcolor":TX,"xtick.color":MU,"ytick.color":MU,"font.family":"DejaVu Sans"})
S=[l for l in open(W+"/search.txt") if l.startswith("as ") and l[7]==" "]; val=[(l[:7],re.search(r"overlap (\S+)",l)[1],re.search(r"other (\S+)",l)[1],re.search(r"place (.*?) overlap",l)[1],float(re.search(r"irregular (\S+)",l)[1])) for l in S]
def over(t,i): o=F["out"][t]; g=F["T"][t]>0; m=lay(o["rows"][i],F["T"][t],o["mirror"][i],o["p"][i]); im=np.ones((N,N,3))*np.array([12,12,12])/255; im[g&~m]=A; im[m&~g]=B; im[g&m]=G; return im,o["score"][i]
ir=[irregular(F["T"][0]),irregular(F["T"][1])]
def example(l,x):      # the control in first place whose outline is closest to the target in irregularity
    c=[(abs(np.log(v[4]/x)),k) for k,v in enumerate(val) if v[0]==l and v[3]=="1"]; return 2+min(c)[1]
f=plt.figure(figsize=(12.4,7.6),facecolor=BG); gs=f.add_gridspec(2,4,width_ratios=[1,1,1,1.5],wspace=.12,hspace=.32,left=.02,right=.98,top=.9,bottom=.09)
for r,(n,l,x) in enumerate((("DUAL","as DUAL",ir[0]),("FEND","as FEND",ir[1]))):
    k=example(l,x); T=F["true"][k]; q=F["out"][k]; i=np.nonzero((name[q["rows"]]==T[0])|T[1][q["rows"]])[0][0]
    for c,(t,j,h) in enumerate(((r,None,"%s's outline"%n),(r,0,"Best of all drawings"),(k,i,"Control: a drawing\nfound again"))):
        a=f.add_subplot(gs[r,c]); a.axis("off")
        if j is None: im=np.ones((N,N,3))*12/255; im[F["T"][t]>0]=A; s=None
        else: im,s=over(t,j)
        a.imshow(im,interpolation="nearest"); a.set_title(h+("" if s is None else (", " if "Control" in h else "\n")+"overlap %.2f"%s),fontsize=11,color=TX)
    a=f.add_subplot(gs[r,3],facecolor=BG); v=[u for u in val if u[0]==l]; g=np.random.default_rng(0)
    if r==0:      # second test, C
        q=[(z[:5].strip(),float(z.split("middle overlap ")[1])) for z in open(W+"/second.txt") if z[:5].strip() in("DUAL","true","wrong") and "C " in z and "middle overlap" in z]; rowsf=[("wrong drawings, controls","wrong","#8d8d88"),("true drawings, controls","true","#e8e8e6"),("DUAL's 271 candidates","DUAL","#3987e5")]; rowsf=[(h,[b for a_,b in q if a_==k_],c_) for h,k_,c_ in rowsf]; a.set_title("Second test: do the inner pieces fit?",fontsize=11,color=TX); a.set_xlabel("overlap of the pieces, middle value"); a.set_xlim(-.02,1.01)
    else:
        rowsf=[("best wrong drawing, 30 controls",[float(u[2]) for u in v],"#8d8d88"),("true drawing, 30 controls",[float(u[1]) for u in v if u[1]!="nan"],"#e8e8e6"),("FEND's best",[float(F["out"][1]["score"][0])],"#3987e5")]; a.set_title("Overlap of whole outlines",fontsize=11,color=TX); a.set_xlabel("overlap"); a.set_xlim(.35,1.01)
    for y,(h,d,col) in enumerate(rowsf): a.scatter(d,y+(g.uniform(-.15,.15,len(d)) if len(d)>1 else 0),s=26,c=col,lw=0,alpha=.8); a.text(a.get_xlim()[0]+.01,y+.33,h,color=col,va="center",fontsize=11)
    a.set_yticks([]); a.set_ylim(-.4,2.6); a.grid(axis="x",color="#2a2a2a"); a.set_axisbelow(True); a.tick_params(length=0); [p.set_visible(False) for p in a.spines.values()]
f.text(.02,.965,"White: shared.  Blue: only in the target.  Orange: only in the drawing",color=MU,fontsize=11); f.savefig("analysis/vector-sources/vector-sources.png",dpi=110,facecolor=BG)
