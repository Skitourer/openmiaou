import sys;sys.path[:0]=['build/nap','build/a16'];import body,pickle,numpy as np,trimesh
from pos import *
(P,T,C),R,LF=pickle.load(open('build/nap/rest.pkl','rb'))
def full(b):
    p=R[b];n=len(p);u=np.linspace(0,1,n)
    x=-9.5*(1-np.clip((p[:,1]-162)/45,0,1)**1) if 0 else np.interp(p[:,1],[162,170,200,400],[-9.5,-8.5,0,0])
    k=p[:,1].argmax();x[k:]=x[k];x=x*(1-np.clip((np.arange(n)-45)/40,0,1))
    Q=np.c_[x,p];t=np.gradient(Q,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]
    a0=np.arctan2(C[-1][0],C[-1][1]);w=np.clip(np.arange(n)/22,0,1);ang=a0*(1-(3*w**2-2*w**3))
    # normale : c de base = rotation de t dans yz
    c=np.c_[0*x,t[:,2],-t[:,1]];cz=np.c_[np.sin(ang),np.cos(ang),0*ang]
    c=np.where(np.arange(n)[:,None]<24,cz,c);c-=t*(c*t).sum(1)[:,None];c/=np.linalg.norm(c,axis=1)[:,None]
    return np.r_[P[:-1],Q],np.r_[T[:-1],t],np.r_[C[:-1],c]
def wf(vieux=False):
    PP=full(0);
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(PP[0],axis=0),axis=1))][-1]
    return (lambda s:16.) if vieux else (lambda s:float(np.interp(s,[0,L-23,L-20.5,L],[11.5,11.5,16,16])))
if __name__=='__main__':
    A=all_('build/s18',skip='nappe|faisceau|fils_cou')
    for v in(False,True):
        m=body.mesh(full(0),wf(v),.3);m.export('build/nap/n%d.stl'%v);print('largeur',v,'aire/ferm',m.is_watertight)
        for n,o in A.items():
            if (o.bounds[0]>m.bounds[1]+1.5).any() or (o.bounds[1]<m.bounds[0]-1.5).any():continue
            q=m.vertices[24:-12];q=q[((q>o.bounds[0]-1.5)&(q<o.bounds[1]+1.5)).all(1)]
            if not len(q):continue
            d=trimesh.proximity.signed_distance(o,q);k=d.argmax()
            if d[k]>-1:print('  ',n,round(-d[k],2),q[k].round(1).tolist())
