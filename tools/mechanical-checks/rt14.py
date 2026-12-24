import sys;sys.path.insert(0,'build/a16')
from pos import *
import json,heapq
from numba import njit
from scipy.ndimage import distance_transform_edt as edt,label
H=1.;lo=np.array([-72.,-74,35]);hi=np.array([72.,78,206]);n=((hi-lo)/H).astype(int)+1
SH=('bas','haut','joue_d','joue_g','trappe');EXT=('roue','pneu','cabochon','queue','bout','patin','patte_','moteur_d','moteur_g','toucher_dos','cou$','servo_tete','masque','crane')
M=all_('build/s16');np.random.seed(1);occ=np.zeros(n,bool);osh=np.zeros(n,bool)
def mark(o,t,d=9):
    if (t.bounds[0]>hi).any() or (t.bounds[1]<lo).any():return
    p=t.sample(int(min(700000,t.area*d+500)));i=np.round((p-lo)/H).astype(int);m=((i>=0)&(i<n)).all(1);o[tuple(i[m].T)]=1
for k,t in M.items():
    if k.startswith(('cable','fil','bus_','faisceau')):continue
    if k in('roue_d','pneu_d','cabochon_d','roue_g','pneu_g','cabochon_g'):continue
    mark(osh if k in SH else occ,t)
for a in range(-14,36,5):
    for k in('hanche','servo_bascule','moyeu_queue'):
        t=M[k].copy();t.apply_transform(trimesh.transformations.rotation_matrix(np.radians(a),[1,0,0],[0,58,80]));mark(occ,t)
i0=lambda x,k:int((x-lo[k])/H);occ[i0(21,0):i0(38,0)+1,i0(3,1):i0(74,1),i0(60,2):i0(107,2)]=1
# zone que touche le bout d'un doigt (rayon 8) coques ôtées
D0=edt(~occ);D0f=D0>8;lab,_=label(np.pad(D0f,1,constant_values=True));ext=(lab==lab[0,0,0])[1:-1,1:-1,1:-1];touch=edt(~ext)<=11
print('touchable',round(touch[~occ].mean(),2),flush=True)
occ|=osh
@njit
def astar(D,T,A,B,r,free):
    n0,n1,n2=D.shape;g=np.full(D.shape,1e9,np.float32);P=np.full(D.shape,-1,np.int32);g[A]=0;pq=[(0.0,A)]
    while pq:
        f,c=heapq.heappop(pq)
        if c==B:break
        for i in(-1,0,1):
            for j in(-1,0,1):
                for k in(-1,0,1):
                    if i==0 and j==0 and k==0:continue
                    q=(c[0]+i,c[1]+j,c[2]+k)
                    if not(0<=q[0]<n0 and 0<=q[1]<n1 and 0<=q[2]<n2):continue
                    near=min(abs(q[0]-A[0])+abs(q[1]-A[1])+abs(q[2]-A[2]),abs(q[0]-B[0])+abs(q[1]-B[1])+abs(q[2]-B[2]))
                    d=D[q]
                    if d<r and near>free:continue
                    e=(i*i+j*j+k*k)**.5*(1+max(0.,r+1.5-d)**2/3)*(1. if T[q] else 3.5)
                    v=g[c]+e
                    if v<g[q]-1e-4:
                        g[q]=v;P[q]=(c[0]*n1+c[1])*n2+c[2];h=((q[0]-B[0])**2+(q[1]-B[1])**2+(q[2]-B[2])**2)**.5;heapq.heappush(pq,(v+h,q))
    return P
def path(a,b,r,D,free):
    A=tuple(int(x) for x in np.round((np.array(a)-lo)/H));B=tuple(int(x) for x in np.round((np.array(b)-lo)/H));P=astar(D,touch,A,B,r,free)
    if P[B]<0:return None
    o=[B]
    while o[-1]!=A:
        v=int(P[o[-1]]);v,k=divmod(v,D.shape[2]);i,j=divmod(v,D.shape[1]);o.append((i,j,k))
    p=[np.array(x)*H+lo for x in o[::-1]];p[0]=np.array(a,float);p[-1]=np.array(b,float);return p
def rdp(p,e):
    if len(p)<3:return p
    a,b=p[0],p[-1];u=b-a;L=np.linalg.norm(u);d=[np.linalg.norm(np.cross(q-a,u))/L if L else np.linalg.norm(q-a) for q in p[1:-1]];i=int(np.argmax(d))
    return [a,b] if d[i]<e else rdp(p[:i+2],e)[:-1]+rdp(p[i+1:],e)
out={}
def add(name,s,d,mir=False):
    out.setdefault(name,[]).append(([np.round(x,1).tolist() for x in np.array(s,float)],d))
    s=np.array(s,float)
    for a,b in zip(s[:-1],s[1:]):
        for t in np.linspace(0,1,int(np.linalg.norm(b-a))+2):
            c=a+(b-a)*t
            for q in((c,c*[-1,1,1]) if mir else (c,)):
                i=np.round((q-lo)/H).astype(int);k=int(np.ceil(d/2+.4));occ[tuple(slice(max(0,v-k+1),v+k) for v in i)]=1
def route(name,pts,d,free=5,mir=False):
    D=(edt(~occ)*H).astype(np.float32);full=[]
    for a,b in zip(pts[:-1],pts[1:]):
        p=None
        for r in(d/2+1.2,d/2+.7,d/2+.3,d/2-.2):
            p=path(a,b,r,D,free)
            if p:break
        if not p:print(name,'PAS DE CHEMIN',a,b,flush=True);return
        full+=p if not full else p[1:]
    q=np.array(full);i=np.round((q-lo)/H).astype(int);tc=touch[tuple(i.T)];s=q.copy()
    for _ in range(3):s[1:-1]=(s[:-2]+2*s[1:-1]+s[2:])/4
    s=rdp(list(s),.45);L=np.linalg.norm(np.diff(q,axis=0),axis=1).sum()
    print(name,'jeu r',round(r,1),'pts',len(s),'longueur',round(L),'touchable %d %%'%(100*tc.mean()),'pire zone',q[~tc][len(q[~tc])//2].tolist() if (~tc).any() else '',flush=True);add(name,s,d,mir)
exec(open('build/a16/list14.py').read())
json.dump(out,open('build/a16/cab.json','w'))
