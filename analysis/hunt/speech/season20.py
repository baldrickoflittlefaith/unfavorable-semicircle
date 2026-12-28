# season20_slices.csv: each season-20 video in upload order -> DELOCK slice and the letters heard in it
import sys,csv; sys.path.insert(0,sys.argv[1]); from lib import *
T0={"8f19374a":3.831,"503ad160":8.792,"38d8013a":13.903,"63577f5e":18.814,"73a004fa":23.875,"f3dad535":28.736,"ceb717e9":33.948,"deb03697":38.809,"2fab3be4":43.870,"5049549c":48.831,"0bc3ff03":53.845,"56684d9a":58.853,"ab6f875d":63.814,"c4fe3560":68.775,"7498c114":73.836,"3dd82a27":78.797,"beb1204d":83.909,"8885030d":88.769,"addaafbd":93.781,"991c371a":98.791,"fd50872b":103.903,"a75ba0f4":108.864,"b7b4fc7d":113.775,"ce8146a3":118.886,"f6465a3d":123.797,"c9a90b31":168.797,"cd022736":-1.13}
LT={"38d8013a":"I","63577f5e":"A(M cut)","f3dad535":"O T","ceb717e9":"H"}
w=csv.writer(open(R+"/season20_slices.csv","w")); w.writerow("order,title,audio_md5,old_label,delock_start_s,slice,letters".split(",")); out=[]
for r in csv.DictReader(open(S+"/hunt/videos.csv")):
    if r["season"]=="20": h=r["audio_md5"][:8]; w.writerow([r["order"],r["title"],h,r["char"],T0[h],round((T0[h]-3.8)/5),LT.get(h,"")]); out.append(LT.get(h,"."))
print("".join(o[0] if o!="O T" else "(OT)" for o in out)); print(len(out))
from math import lgamma
import collections
