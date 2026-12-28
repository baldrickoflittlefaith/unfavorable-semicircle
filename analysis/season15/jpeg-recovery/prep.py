import pickle,numpy as np
d=pickle.load(open(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+'/inputs/noise.pkl','rb'))
o={}
for m,v in d.items():
    if m[:8] in('caf5ccfe','d7eb3980','06c77a84','58d1586a','425f50ca','a77b5c54','b99377a0','c0ac3904'):o[m[:8]]=v['a'][:,0].astype('f4')
np.savez('clips.npz',**o)
for a,b in(('caf5ccfe','b99377a0'),('d7eb3980','c0ac3904')):
    x,y=o[a],o[b];n=min(len(x),len(y));print(a,b,'max diff',abs(x[:n]-y[:n]).max(),'rms diff',(x[:n]-y[:n])[1500:14900].std(),'identical',np.array_equal(x[:n],y[:n]))
