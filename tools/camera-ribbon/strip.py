import numpy as np
from scipy.spatial.transform import Rotation as R
class S:
    def __init__(s,p,t,c,ds=.5):
        s.p=np.array(p,float);s.t=np.array(t,float);s.c=np.array(c,float);s.ds=ds;s.P=[s.p.copy()];s.T=[s.t.copy()];s.C=[s.c.copy()];s.L=0
    def go(s,L,axis=None,ang=0):
        n=max(1,int(np.ceil(L/s.ds)))
        for i in range(n):
            if axis is not None:
                h=R.from_rotvec(np.array(axis)*ang/n/2);s.t=h.apply(s.t);s.c=h.apply(s.c)
            s.p=s.p+s.t*L/n
            if axis is not None:s.t=h.apply(s.t);s.c=h.apply(s.c)
            s.P.append(s.p.copy());s.T.append(s.t.copy());s.C.append(s.c.copy())
        s.L+=L;return s
    def bend(s,to,r):
        a=np.cross(s.t,to);return s.go(np.pi/2*r,a,np.pi/2)
    def roll(s,to,r,side):  # pli doux à 45° : side=+1 roule vers +c, -1 vers -c
        d=(s.t+np.array(to,float))/np.sqrt(2);e=(s.t-np.array(to,float))/np.sqrt(2) # t=cos e + sin d
        # rotation autour de d de pi, sens tel que e parte vers side*c
        a=np.sign(np.dot(np.cross(d,e),s.c*side));s.go(np.pi*r*np.sqrt(2),d*a,np.pi);return s
    def arr(s):return np.array(s.P),np.array(s.T),np.array(s.C)
X=np.eye(3)[0];Y=np.eye(3)[1];Z=np.eye(3)[2]
def corps(h,yo=-24.5,xs=-23,r=2.,rf=1.5,ztop=162,k1=1,k2=1,y0=19.5):
    s=S([-11,y0,121.8],Z,-X)          # contacts vers les prises réseau (-X)
    s.go(h-r-121.8);s.bend(-X,r);
    s.go(12-2*r-0 if False else abs(xs+11)-2*r);s.bend(-Z,r)
    s.go(5.75);s.roll(-Y,rf,k1)
    # avance vers l'avant jusqu'au coin
    s.go(s.p[1]-(yo+3));s.bend(X,3)
    s.go(max(0,-s.p[0]-0 -0.0));  # corrigé ensuite
    return s
if __name__=='__main__':
    for h in(134,136):
        s=corps(h);print(h,s.p,s.t,s.c,round(s.L,1))
        q=s.L;s.roll(Z,1.5,1);print('après pli',s.p.round(2),s.t.round(2),s.c.round(2),s.L-q)
