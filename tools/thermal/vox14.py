import sys;sys.path.insert(0,'build/a14');sys.path.insert(1,'build/th')
from pos import *;import json
from numba import njit
d=np.load('build/th/vox35.npz');NM=json.load(open('build/th/names.json'));V0=d['V'];lo=d['lo'];H=float(d['H']);out=d['out'];n=V0.shape
SH=[NM.index(k) for k in('bas','haut','trappe','joue_d','joue_g')];N=np.where(np.isin(V0,SH),V0,0).astype(V0.dtype)
@njit
def vox(T,lo,H,nx,ny,nz):
    # parité le long de z, centres légèrement décalés
    o=np.zeros((nx,ny,nz),np.uint8)
    for t in range(len(T)):
        a,b,c=T[t];d=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if abs(d)<1e-12:continue
        i0=max(0,int((min(a[0],b[0],c[0])-lo[0])/H-1));i1=min(nx-1,int((max(a[0],b[0],c[0])-lo[0])/H+1));j0=max(0,int((min(a[1],b[1],c[1])-lo[1])/H-1));j1=min(ny-1,int((max(a[1],b[1],c[1])-lo[1])/H+1))
        for i in range(i0,i1+1):
            for j in range(j0,j1+1):
                x=lo[0]+H*(i+.5)+.0137;y=lo[1]+H*(j+.5)+.0219
                u=((x-a[0])*(c[1]-a[1])-(y-a[1])*(c[0]-a[0]))/d;v=((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/d
                if u<0 or v<0 or u+v>1:continue
                z=a[2]+u*(b[2]-a[2])+v*(c[2]-a[2]);k=int(np.ceil((z-lo[2])/H-.5));k=max(k,0)
                for q in range(k,nz):o[i,j,q]^=1
    return o
new=['support_charge']
for k in new:
    if k not in NM:NM.append(k)
import os
for k in NM[1:]:
    if k in('bas','haut','trappe','joue_d','joue_g','extension','ventilateur','conduit','collier','toucher_dos'):continue
    try:m=load('build/s14b',k)
    except Exception as e:print('absent',k);continue
    o=vox(m.triangles.astype(float),lo,H,*n)>0;o&=(N==0)|(k in('pi5','batterie','carte'))&~np.isin(N,SH);N[o]=NM.index(k)
    if k in('pi5','batterie','carte','servo_queue'):print(k,round(o.sum()*H**3),round(m.volume),'mm3')
json.dump(NM,open('build/th/names14.json','w'));np.savez('build/th/vox14.npz',V=N,lo=lo,H=H,out=out)
