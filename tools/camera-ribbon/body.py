# trajet corps : 1 pli doux, contacts vers les prises réseau ; repère monde
import sys;sys.path.insert(0,'build/nap');from strip import *
def corps(h=146,al=13,xf=-19,yb=-28,rb=6,r=3,rf=1.5,ztop=162.2,zc=121.8):
    s=S([-11,19.5,zc],Z,-X);s.go(h-r-zc);s.bend(-X,r)
    a=np.radians(al);H=np.array([np.sin(a),-np.cos(a),0])
    # pli : axe = bissectrice de -X et H
    s.go(max(0,(s.p[0]-xf)));t0=s.t.copy()
    d=(s.t+H);d/=np.linalg.norm(d);e=s.t-d*s.t.dot(d);sn=np.linalg.norm(e)
    ax=np.sign(np.dot(np.cross(d,e),s.c*FS))*d
    s.go(np.pi*rf/sn,ax,np.pi)
    s.go((s.p[1]-(yb+rb*np.cos(a)))/np.cos(a));s.bend(Z,rb);s.go(ztop-s.p[2]);return s
FS=1
def mesh(s,wf,t=.3):
    import trimesh
    P,T,C=s;W=np.cross(T,C);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    w=np.array([wf(x) for x in L])[:,None]/2
    V=np.stack([P-W*w-C*t/2,P+W*w-C*t/2,P+W*w+C*t/2,P-W*w+C*t/2],1);n=len(P);F=[]
    for i in range(n-1):
        for k in range(4):
            a,b,c,d=4*i+k,4*i+(k+1)%4,4*i+4+(k+1)%4,4*i+4+k;F+=[[a,b,c],[a,c,d]]
    F+=[[0,2,1],[0,3,2]];q=4*(n-1);F+=[[q,q+1,q+2],[q,q+2,q+3]]
    m=trimesh.Trimesh(V.reshape(-1,3),F,process=False);m.fix_normals();return m
if __name__=='__main__':
    sys.path.insert(0,'build/a16');from pos import *;import trimesh
    A=all_('build/s18',skip='nappe')
    cm={}
    for FS in(1,-1):
      for h,al,xf in((146,13,-19),(145,16,-22),(144,13,-19),(147,13,-19)):
        s=corps(h,al,xf);P,T,C=s.arr();m=mesh((P,T,C),lambda x:11.5,.4)
        print('pli',FS,h,al,xf,'L',round(s.L,1),'fin',s.p.round(1),s.t.round(2),s.c.round(2),end=' : ')
        for n,o in A.items():
            if (o.bounds[0]>m.bounds[1]+1.5).any() or (o.bounds[1]<m.bounds[0]-1.5).any():continue
            pts=m.vertices[4*6:]
            if n not in cm:cm[n]=trimesh.proximity.ProximityQuery(o)
            d=cm[n].signed_distance(pts[::2]);k=d.argmax()
            if d[k]>-1:print(n,round(-d[k],2),pts[::2][k].round(0).tolist(),end='; ')
        print()
