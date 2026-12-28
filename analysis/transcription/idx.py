import sys,struct
for p in sys.argv[1:]:
    with open(p,"rb") as f:
        if p.endswith(".mp4"):
            o=[];pos=0
            while True:
                f.seek(pos);h=f.read(16)
                if len(h)<8: break
                n,t=struct.unpack(">I4s",h[:8]); n=struct.unpack(">Q",h[8:16])[0] if n==1 else n
                o.append(t.decode("latin1"));
                if n<8: break
                pos+=n
            print("FRONT" if "moov" in o and o.index("moov")<o.index("mdat") else "END  ",o[:6],p)
        elif p.endswith(".webm"):
            d=f.read(3_000_000);c=d.find(b"\x1c\x53\xbb\x6b");k=d.find(b"\x1f\x43\xb6\x75");print("FRONT" if 0<=c<k else "END  ",p)
