exec(open('rend.py').read())
def col(ims,name):
    H=sum(i.height+6 for i in ims);s=Image.new('RGB',(max(i.width for i in ims),H),(90,90,140));q=0
    for i in ims:s.paste(i.convert('RGB'),(0,q));q+=i.height+6
    s.save(name);print(name,s.size)
def big(sub,ch,B,how,w,sx=2,sy=4,**k):
    p=tile(sub,ch,B,how,w,maxw=9999,**k);return p.resize((int(p.width*sx),p.height*sy),0)
col([big('BROTHER 15','R',64,'mean',1428,1,3),big('BROTHER 45','L',64,'mean',1428,1,3)],'r4.png')
row([tile('BRINE 12','L',16,'pp',238,rows=1000),tile('GOLDEN','L',64,'mean',35,st=2990299,rows=900,sc=3),tile('GOLDEN','L',768,'pp',890,rows=900,maxw=300),tile('N_ BRILL','L',2048,'rms',216,rows=900),tile('BRING-XmpxptOVfi4.mp4','L',64,'pp',42,st=60000,rows=900,sc=3),tile('RELOCK','R',16,'rms',136,st=2956083,rows=900)],'r5.png')
row([tile('CULLET','L',384,'mean',80,st=1650000,rows=900,sc=2),tile('LOVE','L',32,'rms',30,rows=900,sc=3),tile('HARVEST','L',256,'mean',61,st=3718056,rows=900,sc=2),tile('UPRIGHT','L',16,'mean',141,rows=900),tile('UPRIGHT','L',16,'mean',137,rows=900),tile('RATE','L',1024,'mean',758,rows=300,sc=1),tile('LANYARD','L',48,'mean',27,rows=900,sc=3)],'r6.png')
