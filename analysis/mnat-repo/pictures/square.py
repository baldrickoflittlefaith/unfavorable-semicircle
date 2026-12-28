"BROTHER: is one square of the picture at two places? Reads the true-size picture made by analysis/brother-texture (512 x 512). Run from the project folder."
import numpy as np, resource
from PIL import Image
from scipy.ndimage import uniform_filter
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
I=np.asarray(Image.open("analysis/brother-texture/brother-exact.png").convert("RGB")).astype(int)
if I.shape[0]==1024: I=I[::2,::2]
assert I.shape==(512,512,3)
lit=I.max(2)>60
print("lit: %.3f of the pixels"%lit.mean())
def same(dy,dx):
    J=np.roll(I,(-dy,-dx),(0,1));l=np.roll(lit,(-dy,-dx),(0,1))
    return lit&l&(abs(I-J).max(2)<=24), lit|l
# all 262,143 moves at once: pixels are sorted into colour classes (each channel above or below 128), and each class is laid on itself
k=np.where(lit,1+(I>128)@np.array([4,2,1]),0);F=np.fft.fft2
ac=lambda z:np.rint(np.fft.ifft2(np.abs(F(z.astype(float)))**2).real)
eq=sum(ac(k==c) for c in range(1,9));both=2*lit.sum()-ac(lit);s=eq/both;s[0,0]=0
o=np.argsort(s.ravel())[::-1][:8]
print("moves with the largest share of equal lit pixels:",[(int(i//512),int(i%512),round(float(s.ravel()[i]),4)) for i in o],"median %.4f"%np.median(s))
a,b=same(256,256)
# share in windows of 16 x 16 at every place of the first half
w=lambda x:uniform_filter(x.astype(float),15,mode="wrap")
m=w(a)/np.maximum(w(b),1e-3)

a0,b0=same(256,250);m0=w(a0)/np.maximum(w(b0),1e-3)
print("windows above 0.3: %.3f of the places at 256,256 and %.3f at 256,250"%((m>.3).mean(),(m0>.3).mean()))
