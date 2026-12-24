import trimesh,numpy as np,json,sys,os,re
src,out=sys.argv[1:3];os.makedirs(out,exist_ok=True)
sys.path.insert(0,'build/a7')
from pos import *
from pos import load as pload
COL=json.load(open('build/film/colors.json'))
names=[f[:-4] for f in sorted(os.listdir(src)) if f.endswith('.stl')]
J=jobs(names)
man={}
for a,b,m in J:
    t=pload(src,a,m)
    F=t.faces;V=t.vertices;fn=t.face_normals;ar=t.area_faces
    # normales lissées par arêtes < 32 deg
    ang=t.face_adjacency_angles;adj=t.face_adjacency
    smooth=ang<np.radians(32)
    # regroupe les coins : pour chaque coin, moyenne des faces voisines de normale proche
    order=np.argsort(F.ravel(),kind='stable');vf=t.vertex_faces
    N=np.zeros((len(F),3,3))
    cosl=np.cos(np.radians(38))
    for k in range(3):
        nb=vf[F[:,k]];mask=nb>=0
        nn=fn[np.where(mask,nb,0)];d=np.einsum('ijk,ik->ij',nn,fn)
        w=(mask&(d>cosl))*ar[np.where(mask,nb,0)]
        q=(nn*w[...,None]).sum(1);N[:,k]=q/np.maximum(np.linalg.norm(q,axis=1,keepdims=True),1e-9)
    P=V[F].reshape(-1,3).astype(np.float32);N=N.reshape(-1,3)
    E=t.face_adjacency_edges[~smooth]
    L=V[E].reshape(-1,3).astype(np.float32)
    ni=(np.clip(N,-1,1)*32767).astype(np.int16)
    with open(f'{out}/{b}.bin','wb') as f:
        f.write(np.array([len(P),len(L)],np.uint32).tobytes());f.write(P.tobytes());f.write(L.tobytes());f.write(ni.tobytes())
    key=re.sub(r'(_[dgc]|_\d)$','',b);man[b]=dict(c=COL.get(b) or COL.get(key) or '#b9bec8',b=t.bounds.round(2).tolist(),n=len(F))
json.dump(man,open(f'{out}/man.json','w'))
print(len(man),sum(v['n'] for v in man.values()),'faces',[k for k in man if not(COL.get(k) or COL.get(re.sub(r'(_[dgc]|_\d)$','',k)))])
