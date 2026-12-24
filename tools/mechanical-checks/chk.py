import sys;sys.path.insert(0,'build/a16')
from pos import *
import manifold3d as mf
S=sys.argv[1];N=[q for q in sys.argv[2:] if q[0]!='-'];M=all_(S)
def m(t):return mf.Manifold(mf.Mesh(np.asarray(t.vertices,np.float32),np.asarray(t.faces,np.uint32)))
mm={}
for a in N:
    for k,t in M.items():
        if k==a or (k.startswith(('cable','fil','bus','faisceau','nappe')) and '-c' not in sys.argv):continue
        if ((t.bounds[0]>M[a].bounds[1])|(t.bounds[1]<M[a].bounds[0])).any():continue
        for q in(a,k):
            if q not in mm:mm[q]=m(M[q])
        try:v=(mm[a]^mm[k])
        except Exception as e:print(a,k,e);continue
        if abs(v.volume())>.05:b=np.array(v.bounding_box()).reshape(2,3).round(1);print(a,k,round(v.volume(),2),b.tolist())
    if a in mm and mm[a].is_empty():print(a,'VIDE',mm[a].status())
