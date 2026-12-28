import sys,numpy as np
exec(open(__file__.replace('look','dump')).read().split("if __name__")[0])
a=get(sys.argv[1],sys.argv[2])[1600:].astype('f8')
s=a.reshape(-1);u=(s*128+128)
np.set_printoptions(linewidth=250,suppress=True)
print('head L/R interleaved u8'); 
for i in range(0,68*14,68):print('%6x'%i,' '.join('%3d'%v for v in u[i:i+68].round()))
print('table')
for i0 in(12240,20400,40800,68000):
  for i in range(i0,i0+68*5,68):print('%6x'%i,' '.join('%3d'%v for v in u[i:i+68].round()))
print('mean rec',u[13600:13600+68*400].reshape(-1,68).mean(0).round().astype(int))
print('tail');
for i in(300000,600000,900000):print(u[i:i+60].round(1))
# section map by block stats
for i in range(0,len(u),6000):
    v=u[i:i+6000];print(i,v.mean().round(),v.std().round(),end=' | ')
