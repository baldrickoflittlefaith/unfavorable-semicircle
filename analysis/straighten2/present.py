"""The two present programs, unchanged, on given colours. new(x,W), old(x,W) -> positions"""
from cases import *
import st; from st import *
st.THREADS=int(os.environ.get('S2_THREADS','2'))
sys.path.insert(0,'analysis/season-times'); import common as C2
def new(x,W,hid=None,seed=1): st.MODEL='deepnarrow'; return layout(np.ascontiguousarray(x,np.float32),W,hid,seed=seed)[0]
def old(x,W,hid=None): n=len(x); g=C2.fit(x.astype(float),W,None,np.zeros(n,bool) if hid is None else hid,G=min(3500,int(n*1.2)+50)).astype(int); return np.arange(n)+g-g[0]
