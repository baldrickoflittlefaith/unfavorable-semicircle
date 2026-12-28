"""rate.py PART OF : the measures of CHECKS.txt on every PART-th of OF shares of the sounds"""
from lib import *
def sounds():
    R=[r for r in table() if r[0] in("one-offs/retio","one-offs/wingset")]+[r for r in table() if (r[0].startswith("one-offs/") and 50<=float(r[4])<=400 and r[0] not in("one-offs/retio","one-offs/wingset")) or r[0].startswith(("brine/","brother/"))]
    return [(r[0],P/r[5],min(2,int(r[3])),int(r[2])) for r in R]+[("made/"+f.stem,f,1,SR) for f in sorted((H/"made").glob("*.webm"))]
if __name__=="__main__":
    import json; a,b=map(int,sys.argv[1:3])
    for m,f,ch,sr in sounds()[a::b]:
        x=load(f,sr,ch)
        if x.std()<2e-4: print(json.dumps({"name":m,"silent":1}),flush=True); continue
        if sr!=SR: x=resample_poly(x,147,160) if sr==48000 else resample_poly(x,SR,sr)
        r,_=measure(x,SR); print(json.dumps({"name":m,**{k:(round(float(v),1) if isinstance(v,(float,np.floating)) else v) for k,v in r.items()}}),flush=True)
