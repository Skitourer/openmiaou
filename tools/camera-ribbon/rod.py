import sys,json;sys.path.insert(0,'build/a16')
from pos import *
import shapely,re
from scipy.ndimage import distance_transform_edt as edt,map_coordinates as mc,binary_fill_holes
G=.25;Y0,Y1,Z0,Z1=-72,12,150,312;ys=np.arange(Y0,Y1,G);zs=np.arange(Z0,Z1,G);YY,ZZ=np.meshgrid(ys,zs,indexing='ij')
HEAD='etrier carte_tete chassis_face camera truffe masque crane toucher_tete servo_oreille_d servo_oreille_g oeil_d oeil_g'.split()
NECK='cou servo_tete bus_servo_tete'.split()
BODY='etagere servo_cou bride_cou collier bas haut haut_parleur berceau_hp barre_hp entretoise_3 entretoise_4 support_capteur capteur_distance'.split()
XS=[-5.8,-3,0.01,3,5.8]
def polys(src,n):
    m=load(src,n);out=[]
    for x in XS:
        if x<m.bounds[0][0] or x>m.bounds[1][0]:continue
        s=m.section(plane_origin=[x,0,0],plane_normal=[1,0,0])
        if s is None:continue
        L=[p[:,1:] for p in s.discrete if len(p)>3];q=None
        for p in L:
            g=shapely.Polygon(p).buffer(0);q=g if q is None else q.symmetric_difference(g)
        out.append(q)
    return shapely.unary_union(out) if out else None
def tilt(g,a):return shapely.affinity.rotate(g,a,origin=(0,258.5))
import shapely.affinity
def build(src,body):
    P={k:shapely.unary_union([p for p in(polys(src,n) for n in L if n in B) if p is not None]) for k,L in(('h',HEAD),('n',NECK),('b',body))}
    return P
def field(P,a):
    # rotation autour de x de +a : (y,z)->(y cos - z sin, ...) = rotation directe du plan (y,z)
    g=shapely.unary_union([P['b'],P['n'],tilt(P['h'],a)]);I=shapely.contains_xy(g,YY,ZZ)
    return np.where(I,-edt(I)*G,edt(~I)*G),g
def solve(F,p0,t0,p1,t1,L,init,n=100,it=30000,r=.5):
    ds=L/(n-1);p=init.copy();gy,gz=np.gradient(F,G)
    f=lambda A,q:mc(A,[(q[:,0]-Y0)/G,(q[:,1]-Z0)/G],order=1,mode='nearest')
    e=np.r_[0:n-1:2],np.r_[1:n-1:2]
    for k in range(it):
        p[0]=p0;p[1]=p0+t0*ds;p[-1]=p1;p[-2]=p1+t1*ds
        # flexion : gradient de somme|p-1 -2p +p+1|^2
        c=p[:-2]-2*p[1:-1]+p[2:];g=np.zeros_like(p);g[:-2]+=c;g[1:-1]-=2*c;g[2:]+=c;g[:2]=0;g[-2:]=0
        p-=.1*g
        if k%2==0:
            d=f(F,p);m=d<r
            if m.any():
                q=p[m];N=np.c_[f(gy,q),f(gz,q)];N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;p[m]+=N*np.minimum(r-d[m],.3)[:,None]
        for _ in range(3):
            for s in e:
                v=p[s+1]-p[s];l=np.linalg.norm(v,axis=1)[:,None];w=.5*(1-ds/l)*v;p[s]+=w;p[s+1]-=w
            p[0]=p0;p[1]=p0+t0*ds;p[-1]=p1;p[-2]=p1+t1*ds
    v=np.diff(p,axis=0);l=np.linalg.norm(v,axis=1);an=np.arctan2(v[:,1],v[:,0]);da=np.abs((np.diff(an)+np.pi)%(2*np.pi)-np.pi)
    return p,ds/np.maximum(da,1e-6).max(),l.max()/ds-1,f(F,p)
def rs(p,n):
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];u=np.linspace(0,s[-1],n);return np.c_[np.interp(u,s,p[:,0]),np.interp(u,s,p[:,1])]
def cam(a,c0=(-58,256.1)):
    a=np.radians(a);R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]);return R@(np.array(c0)-[0,258.5])+[0,258.5],R@[0,1.]
if __name__=='__main__':
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
    from multiprocessing import Pool
    P=build('build/s18',BODY);import pickle;pickle.dump(P,open('build/nap/P.pkl','wb'))
    init=np.array([[-28,162],[-26,180],[-16,203],[-15.5,240],[-20,262],[-35,285],[-47,285],[-57,270],[-58,256]],float)
    def job(j):
        L,a=j;F,g=field(P,0);p=rs(init,100)
        c,t=cam(0);p,R_,e,d=solve(F,np.array([-28,162.2]),np.array([0,1.]),c,t,L,p,it=15000)
        for b in np.linspace(0,a,max(1,int(abs(a)/5))+1)[1:]:
            F,g=field(P,b);c,t=cam(b);p,R_,e,d=solve(F,np.array([-28,162.2]),np.array([0,1.]),c,t,L,p,it=6000)
        return L,a,p,R_,e,d.min(),g
    J=[(L,a) for L in(180,190,198) for a in(-40,0,15)]
    with Pool(4) as Q:R=Q.map(job,J,chunksize=1)
    fig,ax=plt.subplots(3,3,figsize=(13,17))
    for x,(L,a,p,r,e,d,g) in zip(ax.flat,R):
        print(L,a,'rayon min',round(r,1),'allong.',round(e*100,1),'% jeu',round(d,2))
        for q in getattr(g,'geoms',[g]):x.fill(*q.exterior.xy,color='.8');[x.fill(*i.xy,color='w') for i in q.interiors]
        x.plot(p[:,0],p[:,1],'r-');x.set_aspect('equal');x.set_xlim(Y0,Y1);x.set_ylim(Z0,Z1);x.set_title(f'{L} {a}')
    plt.tight_layout();plt.savefig('build/nap/rod.png',dpi=60)
