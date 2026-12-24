# aud.py film.json stldir : contrôle chaque vis contre les pièces réelles
import sys,json,numpy as np,trimesh,os,re
sys.path.insert(0,'build/film')
film,src=sys.argv[1:3]
sys.path.insert(0,'build/a16')
from pos import *
d=json.load(open(film))
M=all_(src,'nappe|cable|fil|bus_|faisceau|iris|reflet|insert|pneu|cabochon')
NOM={'M3':3,'M2,5':2.5,'M2':2};HEAD={'M3':5.5,'M2,5':4.5,'M2':3.8}
step={}

def inside(t,P):
    c=np.zeros(len(P))
    for v in ([.0123,.0317,1],[1,.0217,.0131],[.0171,1,.0291]):
        v=np.array(v)/np.linalg.norm(v)
        loc,ir,_=t.ray.intersects_location(P,np.tile(v,(len(P),1)))
        # parité, doublons fusionnés
        n=np.zeros(len(P),int)
        if len(ir):
            k=np.round(np.einsum('ij,j->i',loc,v),3);u=np.unique(np.c_[ir,k],axis=0);n=np.bincount(u[:,0].astype(int),minlength=len(P))
        c+=n%2
    return c>=2
ts=np.arange(-.0+.25,0,1)
bad=0
K,N=map(int,sys.argv[3:5])
for q in d[K::N]:
    n=NOM[q['size']];p=np.array(q['p']);u=np.array(q['d'],float);u/=np.linalg.norm(u);L=q['len'];ins=q['kind']=='insert'
    e=np.cross(u,[1,0,0] if abs(u[0])<.8 else [0,1,0]);e/=np.linalg.norm(e);f=np.cross(u,e)
    T_=np.arange(.25,L,.5);R=np.r_[0,np.arange(.5,3.3,.15)];A=np.arange(8)*np.pi/4+.1
    G=np.array([p-u*t+r*(e*np.cos(a)+f*np.sin(a)) for t in T_ for r in R for a in A])
    H=np.array([p-u*.2+r*(e*np.cos(a)+f*np.sin(a)) for r in np.linspace(n/2+.35,HEAD[q['size']]/2-.1,3) for a in A])
    W=np.array([p+u*t+HEAD[q['size']]/2*.9*(e*np.cos(a)+f*np.sin(a)) for t in np.arange(.4,45,1.5) for a in A])
    rep=[];seat=0;thread=0
    for k,t in M.items():
        if ((t.bounds[0]>np.maximum(p,p-u*L)+4)|(t.bounds[1]<np.minimum(p,p-u*L)-4)).any(): pass
        else:
            I=inside(t,G).reshape(len(T_),len(R),len(A))
            if I.any():
                # diamètre du trou à chaque profondeur (médiane des angles) ; matière utile
                full=I[:,0,:].any(1)
                fr_=np.array([[R[np.argmax(I[i,:,j])] if I[i,:,j].any() else 9 for j in range(8)] for i in range(len(T_))])
                dia=2*np.median(fr_,1);around=(fr_<9).mean(1)
                seg=[(T_[i],dia[i],around[i],full[i]) for i in range(len(T_)) if around[i]>=.5]
                if seg:
                    nf=sum(x[3] for x in seg)*.5;gr=sum(.5 for x in seg if not x[3] and x[1]<n-.05);cl=[x[1] for x in seg if not x[3] and x[1]>=n-.05]
                    if ins: gr+=sum(.5 for x in seg if not x[3] and x[1]<=4.4)
                    thread+=gr
                    rep.append(f"{k}: "+(f"PLEIN {nf}mm " if nf else '')+(f"mord {gr}mm (ø{min(x[1] for x in seg if not x[3]):.1f}) " if gr else '')+(f"passe {len(cl)*.5}mm ø{min(cl):.1f}-{max(cl):.1f}" if cl else ''))
            seat=max(seat,inside(t,H).mean())
    blk=[]
    lo=np.minimum(p,p+u*45)-4;hi=np.maximum(p,p+u*45)+4
    print(f"{q['id']:4} {q['size']}x{L} {'insert' if ins else 'vis'} | {step.get(q['id'],'')[:32]:32} | appui {seat:.0%} | {' ; '.join(rep) or 'VIDE'}")
