exec(open('d1.py').read().split('its=[]')[0])
np.set_printoptions(linewidth=200)
for k in['caf5ccfe','06c77a84','d7eb3980']:
    a=g(k)['a'][:,0]; x,o=tr(a)
    print(k,'start',o,'levels: black', np.median(x[1500:4500]).round(3),'tail',np.median(x[12600:13400]).round(3), 'after',a[o+len(x)+50:o+len(x)+60].round(3)[:3])
    print('head',(x[:96]*128).round().astype(int))
    print('row126..131',(x[125*48:132*48]*128).round().astype(int).reshape(-1,48))
    im=x[131*48:257*48].reshape(-1,16,3)*128
    print('pixel rows'); 
    for r in(5,40,80,115): print(im[r].round().astype(int).reshape(-1))
