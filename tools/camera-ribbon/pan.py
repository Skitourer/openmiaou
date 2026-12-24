import sys;sys.path[:0]=['build/nap','build/a16']
from pos import *
import trimesh,pickle
from scipy.ndimage import distance_transform_edt as edt,map_coordinates as mc
g=.6;lo=np.array([-32,-44,150.]);n=(np.array([64,60,66])/g).astype(int)
ax=[lo[i]+g*(np.arange(n[i])+.5) for i in range(3)];GG=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,3)
import manifold3d as Mf
def vox(names,ang):
    I=np.zeros(n,bool)
    for k in names:
        m=load('build/s18',k);m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(ang),[0,0,1]))
        M=Mf.Manifold(Mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
        for j,z in enumerate(ax[2]):
            c=M.slice(z).to_polygons()
            if not c:continue
            import matplotlib.path as mp
            v=np.concatenate([np.r_[q,q[:1]] for q in c]);cd=np.concatenate([[1]+[2]*(len(q)-1)+[79] for q in c])
            # pair-impair
            XY=np.stack(np.meshgrid(ax[0],ax[1],indexing='ij'),-1).reshape(-1,2);w=np.zeros(len(XY),bool)
            for q in c:w^=mp.Path(q).contains_points(XY)
            I[:,:,j]|=w.reshape(n[0],n[1])
    return I
B0=vox('etagere servo_cou bride_cou collier bas haut haut_parleur berceau_hp barre_hp entretoise_3 entretoise_4 vis'.split()[:-1],0)
def job(a):
    I=B0|vox(['cou'],a);F=np.where(I,-edt(I)*g,edt(~I)*g);gr=np.gradient(F,g)
    f=lambda A,q:mc(A,((q-lo)/g-.5).T,order=1,mode='nearest')
    r=np.radians(a);R=np.array([[np.cos(r),-np.sin(r),0],[np.sin(r),np.cos(r),0],[0,0,1]])
    p0=np.array([-9.5,-26,162.2]);p1=R@np.array([0,-17.4,213.]);pm=R@np.array([0,-17.4,200.])
    u=np.linspace(0,1,70)[:,None];p=np.where(u<.75,p0+(pm-p0)*u/.75,pm+(p1-pm)*(u-.75)/.25)
    for k in range(6000):
        p[1:-1]+=.4*(p[:-2]+p[2:]-2*p[1:-1])
        d=f(F,p);m=d<.8
        if m.any():
            N=np.stack([f(G_,p[m]) for G_ in gr],1);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;p[m]+=N*np.minimum(.8-d[m],.4)[:,None]
        p[0]=p0;p[-1]=p1
    return a,np.linalg.norm(np.diff(p,axis=0),axis=1).sum(),f(F,p).min(),p[::9].round(0).tolist()
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as P:
        for r in P.imap(job,[-70,-45,-20,0,20,45,70]):print(r[0],'plus court',round(r[1],1),'jeu',round(r[2],2),r[3])
