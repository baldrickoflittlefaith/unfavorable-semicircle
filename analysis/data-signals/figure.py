"""python figure.py reach.tsv OUT.png : how many of the four compressed versions of each real recording were recognised, at each speed"""
import sys,ast,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
src=open(__file__.replace("figure.py","reach_table.py")).read();RIGHT=ast.literal_eval(src[src.index("RIGHT=")+6:src.index("\nLEAD=")])
import re;plt.rcParams.update({"xtick.labelsize":15,"ytick.labelsize":16})
rows=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])];SP=sorted({r[2] for r in rows},key=float);kinds=lambda s:{v.rsplit(" ",1)[0] for v in s.split("; ") if v}
N=[("Touch tones 1","dtmf1"),("Touch tones 2","dtmf2"),("Fax call 1","fax3"),("Fax call 2, faint","fax1"),("Modem call 1","dial2"),("Modem call 2, 33,600","dial33600"),("Modem call 3, 56k","dial3"),("Modem call 4, 21,600","dial1"),("Modem call 5, 14,400","dial14400"),("Teletype 1","rtty1"),("Teletype 2","rtty2"),("QPSK31 (radio)","psk31"),("Slow-scan TV 1","sstv1"),("Slow-scan TV 2","sstv2"),("Slow-scan TV 3","sstv_iss"),("Morse 1","morse2"),("Morse 2, 11 signs","morse1"),("Commodore 64 tape","tape_c64")]
cm=LinearSegmentedColormap.from_list("b",["#17181a","#1c3f63","#2a6cab","#5fa3e6","#b7d9ff"]);bg="#0c0c0c"
f,a=plt.subplots(figsize=(10,10.5),facecolor=bg);a.set_facecolor(bg);name={"0.0625":"1/16","0.125":"1/8","0.25":"1/4","0.5":"1/2","1.0":"1","2.0":"2","4.0":"4","8.0":"8","16.0":"16"}
for i,(t,n) in enumerate(N):
    for j,s in enumerate(SP):
        v=[r for r in rows if r[1]==n and r[2]==s and r[3] not in("none","opus64")];k=sum(bool(kinds(r[4])&set(RIGHT[n].split("|"))) for r in v)
        a.add_patch(plt.Rectangle((j-.47,i-.45),.94,.9,color=cm(k/4),lw=0));a.text(j,i,str(k),ha="center",va="center",color="#0c0c0c" if k>=3 else "#d6d6d6",fontsize=17)
a.set_xlim(-.5,len(SP)-.5);a.set_ylim(len(N)-.5,-.5);a.set_xticks(range(len(SP)),[name.get(s,s) for s in SP],color="#c9c9c9");a.set_yticks(range(len(N)),[t for t,_ in N],color="#e4e4e4")
a.xaxis.tick_top();a.tick_params(length=0);a.set_xlabel("Speed at which the recording was played (1 = normal)",color="#c9c9c9",fontsize=16,labelpad=10);a.xaxis.set_label_position("top")
for s in a.spines.values():s.set_visible(False)
f.text(.01,.015,"Number in each box: versions, out of 4, from which the message was read.",color="#9a9a9a",fontsize=14)
plt.tight_layout(rect=(0,.035,1,1));plt.savefig(sys.argv[2],dpi=110,facecolor=bg)
