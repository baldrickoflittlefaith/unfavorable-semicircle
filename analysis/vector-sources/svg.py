"""Filled outlines of an SVG drawing. svg.paths(bytes) -> list of (points, starts, even-odd?, filled?, name)"""
import re, ctypes, os, numpy as np, xml.etree.ElementTree as ET
from ctypes import c_double as D, c_int as I, POINTER as PT, c_char_p, c_uint8
def lib(so):
    L=ctypes.CDLL(so); L.fill.restype=I; L.fill.argtypes=[PT(D),I,PT(I),I,I,D,D,D,PT(c_uint8),I]; L.flatten.restype=I; L.flatten.argtypes=[c_char_p,PT(D),PT(D),I,PT(I),I,PT(I)]; L.rings.restype=D; L.rings.argtypes=[PT(c_uint8),I,I,I,D,PT(c_uint8),PT(D),PT(D)]; return L
L=lib(os.environ["OUTLINE_SO"]); MAX=400000; _o=np.zeros(2*MAX); _s=np.zeros(20000,np.int32); p_=lambda a,t:a.ctypes.data_as(PT(t))
NUM=re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?"); TR=re.compile(r"(matrix|translate|scale|rotate|skewX|skewY)\s*\(([^)]*)\)")
def mat(t):
    M=np.eye(3)
    for k,v in TR.findall(t or ""):
        a=[float(x) for x in NUM.findall(v)]; m=np.eye(3)
        if not a: continue
        if k=="matrix" and len(a)==6: m[:2]=np.array(a).reshape(3,2).T
        elif k=="translate": m[0,2]=a[0]; m[1,2]=a[1] if len(a)>1 else 0
        elif k=="scale": m[0,0]=a[0]; m[1,1]=a[1] if len(a)>1 else a[0]
        elif k=="rotate":
            c,s=np.cos(np.radians(a[0])),np.sin(np.radians(a[0])); m[:2,:2]=[[c,-s],[s,c]]
            if len(a)>2: m[:2,2]=[a[1]-c*a[1]+s*a[2],a[2]-s*a[1]-c*a[2]]
        elif k=="skewX": m[0,1]=np.tan(np.radians(a[0]))
        elif k=="skewY": m[1,0]=np.tan(np.radians(a[0]))
        M=M@m
    return M
def flat(d,M):
    n=I(0); m=np.array([M[0,0],M[1,0],M[0,1],M[1,1],M[0,2],M[1,2]]); k=L.flatten(d.encode("ascii","ignore"),p_(m,D),p_(_o,D),MAX,p_(_s,I),len(_s),ctypes.byref(n)); return _o[:2*k].reshape(-1,2).copy(),_s[:n.value].copy()
def num(e,k,d=0.): m=NUM.match((e.get(k) or "").strip()); return float(m.group()) if m else d
def shape(e,t):
    if t=="path": return e.get("d") or ""
    if t=="rect":
        x,y,w,h=(num(e,k) for k in ("x","y","width","height")); r=min(num(e,"rx",num(e,"ry")),w/2); s=min(num(e,"ry",r),h/2)
        return "" if w<=0 or h<=0 else f"M{x+r} {y}H{x+w-r}A{r} {s} 0 0 1 {x+w} {y+s}V{y+h-s}A{r} {s} 0 0 1 {x+w-r} {y+h}H{x+r}A{r} {s} 0 0 1 {x} {y+h-s}V{y+s}A{r} {s} 0 0 1 {x+r} {y}Z"
    if t in("circle","ellipse"):
        x,y=num(e,"cx"),num(e,"cy"); r=num(e,"r") if t=="circle" else num(e,"rx"); s=r if t=="circle" else num(e,"ry"); return "" if r<=0 or s<=0 else f"M{x-r} {y}A{r} {s} 0 1 1 {x+r} {y}A{r} {s} 0 1 1 {x-r} {y}Z"
    if t in("polygon","polyline"): return "M"+(e.get("points") or "")+"Z"
def paths(b,cap=4000):
    root=ET.fromstring(b); ids={}; css={}; out=[]
    for e in root.iter():
        if not isinstance(e.tag,str): continue
        e.tag=e.tag.rsplit("}",1)[-1]
        if e.get("id"): ids[e.get("id")]=e
        if e.tag=="style" and e.text:
            for s,r in re.findall(r"([^{}]+)\{([^}]*)\}",e.text):
                for c in s.split(","): css.setdefault(c.strip(),{}).update(dict(x.split(":",1) for x in r.replace(" ","").split(";") if ":" in x))
    def walk(e,M,st,deep):
        if len(out)>=cap or not isinstance(e.tag,str) or e.tag in("defs","clipPath","mask","marker","pattern","symbol","metadata","filter","linearGradient","radialGradient","style","title","desc","text","foreignObject") and deep>=0 and not(e.tag=="symbol" and st.get("_use")): return
        st=dict(st); st.pop("_use",None); st["opacity"]="1" if st.get("opacity")!="0" else "0"
        for k in ("fill","fill-rule","display","fill-opacity","opacity","visibility"):
            if e.get(k): st[k]=e.get(k)
        st.update({k:v for k,v in css.get(e.tag,{}).items()})
        for c in (e.get("class") or "").split(): st.update(css.get("."+c,{}))
        if e.get("id") and "#"+e.get("id") in css: st.update(css["#"+e.get("id")])
        if e.get("style"): st.update({k.strip():v.strip() for k,v in (x.split(":",1) for x in e.get("style").split(";") if ":" in x)})
        if st.get("display")=="none": return
        if e.get("transform"): M=M@mat(e.get("transform"))
        t=e.tag
        if t=="use" and deep<8:
            h=e.get("href") or e.get("{http://www.w3.org/1999/xlink}href") or ""; r=ids.get(h.lstrip("#"))
            if r is not None: T=np.eye(3); T[0,2],T[1,2]=num(e,"x"),num(e,"y"); walk(r,M@T,dict(st,_use=1),deep+1)
            return
        d=shape(e,t)
        if d:
            q,s=flat(d,M)
            if len(q)>2 and len(s): zero=lambda k:re.fullmatch(r"0*\.?0+%?",st.get(k,"1")) is not None; out.append((q,s,st.get("fill-rule")=="evenodd",st.get("fill","black") not in("none","transparent") and not zero("fill-opacity") and not zero("opacity") and st.get("visibility")!="hidden",e.get("id") or ""))
        if d is None:
            for c in e: walk(c,M,st,deep)
    walk(root,np.eye(3),{},0); return out
def mask(ps,N,box=None,pad=3):
    """one mask for each path, all in the frame of box (x0,y0,x1,y1)"""
    k,ox,oy=frame(box,N,pad); r=[]
    for q,s,odd,*_ in ps: g=np.zeros((N,N),np.uint8); L.fill(p_(q,D),len(q),p_(s,I),len(s),int(odd),k,ox,oy,p_(g,c_uint8),N); r.append(g)
    return r
def frame(b,N,pad=3): k=(N-2*pad)/max(b[2]-b[0],b[3]-b[1],1e-9); return k,N/2-k*(b[0]+b[2])/2,N/2-k*(b[1]+b[3])/2
def bbox(ps): l=np.min([q.min(0) for q,*_ in ps],0); h=np.max([q.max(0) for q,*_ in ps],0); return [*l,*h]
NR,NA,RMAX=24,96,1.7
def rings(g):
    o=np.zeros((NR,NA),np.uint8); x,y=D(0),D(0); g=np.ascontiguousarray(g,np.uint8); A=L.rings(p_(g,c_uint8),g.shape[0],NR,NA,RMAX,p_(o,c_uint8),ctypes.byref(x),ctypes.byref(y)); return o,A,x.value,y.value
