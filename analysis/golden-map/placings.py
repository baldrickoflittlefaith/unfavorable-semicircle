"Writes the saved placings as plain numbers. usage: placings.py FOLDER"
import sys, json, math, numpy as np
D=sys.argv[1]; A="analysis/golden-map/"; z=np.load(D+"/earth-fit.npz"); F=dict(zip(z["keys"].tolist(),z["rows"])); PR=("equal-area","plate","mercator","conic","orthographic"); o={}; g=math.degrees
for n,k in (("flat, unbent","rigid"),("flat, bent","bent")):
    r=F[f"europe|PANEL|0|0|{k}"]; o[n]=dict(view="flat",projection=PR[int(r[2])],flip=int(r[3]),lon=g(r[5]),lat=g(r[6]),width_km=math.exp(r[7]),turn=g(r[8]),bend=[float(v) for v in r[9:]],first_route=float(r[0]))
e=json.load(open(A+"europe-tilt.json")); p=e["p"]; o["tilted"]=dict(view="tilted",surface="table" if e["flat"] else "globe",lon=g(p[0]),lat=g(p[1]),width_km=math.exp(p[2]),direction=g(p[3]),tilt=g(p[4]),turn=g(p[5]),distance=math.exp(p[6]),first_route=e["whole"])
json.dump(o,open(A+"placings.json","w"),indent=1); print(json.dumps(o,indent=1))
