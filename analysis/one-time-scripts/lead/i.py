import pickle
d=pickle.load(open('/tmp/work/hunt/audio/noise.pkl','rb'))
for m,v in d.items(): print(m[:12],{k:(x.shape,x.dtype) if hasattr(x,'shape') else (x if len(str(x))<150 else str(x)[:150]) for k,x in v.items()})
