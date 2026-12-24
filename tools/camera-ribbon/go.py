import sys;sys.path[:0]=['build/nap'];import body,numpy as np,pickle,shapely
from body import corps
from rod import *
from multiprocessing import Pool
from scipy.optimize import brentq
body.FS=-1
YB,XB,H=-26,-9.5,146
def al(xf):return brentq(lambda a:corps(H,a,xf,yb=YB).p[0]-XB,0,50)
LB=104
xf=brentq(lambda x:corps(H,al(x),x,yb=YB).L-LB,-34,-20);a=al(xf);s=corps(H,a,xf,yb=YB)
print('xf',xf,'angle',a,'L',s.L,s.p,s.t,s.c)
P=pickle.load(open('build/nap/P.pkl','rb'))
P['n']=P['n'].union(shapely.box(-15.35,197,-12,256))   # câble du cou, plaqué contre le servo, derrière la nappe
init=np.array([[YB,162],[-26,180],[-18,203],[-17.5,240],[-20,262],[-35,285],[-47,285],[-57,270],[-58,256]],float)
def job(j):
    L,b1=j;F,g=field(P,0);p=rs(init,100);c,t=cam(0);u=np.array([0,1.]);p0=np.array([YB,162.2])
    p,R_,e,d=solve(F,p0,u,c,t,L,p,it=15000)
    for b in np.linspace(0,b1,max(1,int(abs(b1)/5))+1)[1:]:
        F,g=field(P,b);c,t=cam(b);p,R_,e,d=solve(F,p0,u,c,t,L,p,it=6000)
    return L,b1,p,R_,e,d.min()
if __name__=='__main__':
    LF=300-9.4-s.L;print('libre',LF)
    J=[(l,t) for l in(LF,LF-8,LF-14,LF-18) for t in(-40,0,15)]
    with Pool(4) as Q:R=Q.map(job,J,chunksize=1)
    for r in R:print(round(r[0],1),r[1],'rayon',round(r[3],1),'allong %',round(r[4]*100,2),'jeu',round(r[5],2))
    pickle.dump(([x for x in s.arr()],{r[1]:r[2] for r in R[:3]},LF),open('build/nap/rest.pkl','wb'))
    p=R[1][2];print(p[::6].round(1).tolist())
