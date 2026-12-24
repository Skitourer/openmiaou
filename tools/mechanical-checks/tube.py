# distance libre le long d'un trajet : python tube.py src rayon "x,y,z;..." exclus
import sys;from pos import *
src,r,p=sys.argv[1],float(sys.argv[2]),np.array([list(map(float,q.split(','))) for q in sys.argv[3].split(';')])
S=[]
for a,b in zip(p[:-1],p[1:]):
    n=max(2,int(np.linalg.norm(b-a)/1.0));S+=[a+(b-a)*i/n for i in range(n)]
S=np.array(S+[p[-1]])
from trimesh.proximity import signed_distance
for n,t in all_(src,sys.argv[4] if len(sys.argv)>4 else None).items():
    if ((t.bounds[0]>S.max(0)+r+1)|(t.bounds[1]<S.min(0)-r-1)).any():continue
    d=-signed_distance(t,S);i=d.argmin()
    if d[i]<r+.3:print(n,round(d[i],2),'manque',round(r-d[i],2),S[i].round(1),'points',(d<r).sum())
