# place pour deux doigts d'adulte autour d'une prise. Doigt supposé : bout 16 x 12 mm, puis 18 x 16 au-delà de 22 mm, longueur 75, main 60 mm
import sys;sys.path.insert(0,'build/a16')
from pos import *
from scipy.ndimage import distance_transform_edt as edt
H=1.
def grid(M,names,lo,hi,seed=1):
    n=((hi-lo)/H).astype(int)+1;o=np.zeros(n,bool);np.random.seed(seed)
    for k in names:
        t=M[k]
        if ((t.bounds[0]>hi)|(t.bounds[1]<lo)).any():continue
        p=t.sample(int(min(900000,t.area*7+800)));i=np.floor((p-lo)/H).astype(int);m=((i>=0)&(i<n)).all(1);o[tuple(i[m].T)]=1
    return o
def finger():
    # points du doigt : u le long (0=bout), v largeur, w épaisseur (0 = face d'appui)
    P=[]
    for u in np.arange(0,76,1.5):
        b,h=(16,12) if u<22 else (18,16)
        if u<4:b,h=b*(.6+.1*u),h*(.7+.075*u)
        for v in np.arange(-b/2,b/2+.1,1.6):
            for w in np.arange(.6,h,1.6):
                if (abs(2*v/b)**4+abs(2*w/h-1)**4)<1.05:P.append((u,v,w))
    return np.array(P)
F=finger()
def test(o,lo,c,a,t,half,grip=5,tol=.012):
    """c : arrière de la prise, a : sens de sortie, t : sens de pincement, half : demi-épaisseur selon t"""
    n=np.array(o.shape);w=np.cross(a,t);res=[]
    for s in(1,-1):
        best=(9,0)
        for ang in(0,15,30,45,60,75):
            g=np.radians(ang);d=a*np.cos(g)+s*t*np.sin(g);e=s*t*np.cos(g)-a*np.sin(g)
            p0=c-a*grip+s*t*(half+.2)
            q=p0+F[:,:1]*d+F[:,1:2]*w+F[:,2:]*e
            i=np.floor((q-lo)/H).astype(int);m=((i>=0)&(i<n)).all(1);v=o[tuple(i[m].T)].sum()/len(F)
            best=min(best,(v,ang))
        res.append(best)
    return res
def check(M,names,conns,pad=95):
    for nm,c,a,dims in conns:   # dims : (dir1,h1,dir2,h2)
        c=np.array(c,float);a=np.array(a,float);lo=c-pad;hi=c+pad;o=grid(M,names,lo,hi)
        # efface la prise elle-même
        out=[]
        for t,h in dims:
            t=np.array(t,float);w=np.cross(a,t)
            r=test(o,lo,c,a,t,h);out.append((max(x[0] for x in r),[ (round(float(x[0])*100,1),x[1]) for x in r],t.astype(int).tolist()))
        out.sort(key=lambda x:x[0]);b=out[0]
        print(('OK  ' if b[0]<.012 else 'NON ')+nm,'pince',b[2],'gêne % et angle des 2 doigts',b[1])
