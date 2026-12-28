# DUAL's raw colours, and the rules that take the old stretched numbers back to raw.   Run everything from the project folder.
import numpy as np
from PIL import Image
RAW="analysis/dual-layers/dual-raw-769x769.png"; OLD="analysis/pictures-study/gallery/dual-769x769.png"
P=np.array(Image.open(RAW).convert("RGB")).reshape(-1,3).astype(int); U=np.unique(P,axis=0)
K=np.array([1.2143,1.2319,2.3611]); C=np.array([-19.43,-36.95,-21.25]); BULK=float(np.prod(K)**(1/3))      # stretched = K x raw + C
r_=lambda v:(v-C[0])/K[0]; g_=lambda v:(v-C[1])/K[1]; b_=lambda v:(v-C[2])/K[2]
c15,s15=np.cos(np.radians(15)),np.sin(np.radians(15)); AX="red green blue".split()
