exec(open('d6.py').read().split("if __name__")[0])
L=pickle.load(open('letters.pkl','rb'))
for m,(v,a) in L.items():
    if (v[0],v[1]) in(('3','15'),('2','20')):
        s=a[1500:];e=np.nonzero(np.abs(s)>.012)[0];s=s[:e[-1]+1]
        print(v[:2],v[3],len(s),'dc',s.mean(),'first',e[0]);h,ed=np.histogram(s,100);print('mode',ed[h.argmax()].round(3),h.max()/h.sum())
        for B in(1,2,4):
            for w in(4096,16384):
                hits=[]
                for i in range(0,len(s)//B-w//2,w//2):
                    q=score(red(s,B,'mean')[i:i+w],12,1300)
                    if q:hits.append((int(q[0]),i,q[1],round(float(q[2]),2),round(float(q[3]),2)))
                print(B,w,sorted(hits,reverse=True)[:5])
        grey(s,256,2,name='c3_%s.png'%v[0])
