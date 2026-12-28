import sys,numpy as np,cv2
im=cv2.imread(sys.argv[1])[...,::-1]
def pr(n,a): print(n); print(' '.join('%d,%d,%d'%tuple(v) for v in a))
pr('spot row 855 x780-860',im[855,780:860]); pr('disc row 98 x470-520',im[98,470:520]); pr('col x=30 y 925-1000',im[925:1000,30]); pr('col x=230 y 900-1000',im[900:1000,230]); pr('col x=700 y 900-1000',im[900:1000:2,700])
