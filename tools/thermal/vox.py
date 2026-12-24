import sys;sys.path.insert(0,'build/a7')
from pos import *
H=2.5;lo=np.array([-65.,-65,25]);hi=np.array([65.,80,180]);n=np.round((hi-lo)/H).astype(int)
M=all_('build/sb13');SK=('cable','fil','bus_','faisceau','nappe','masque','crane','etrier','oeil','iris','reflet','truffe','chassis_face','camera','oreille','servo_oreille','insert','moyeu_o','moyeu_d','moyeu_g','carte_tete','toucher_tete','queue','bout','patin','servo_tete','etagere_')
X,Y,Z=[lo[i]+H*(np.arange(n[i])+.5) for i in range(3)]
V=np.zeros(n,np.int16);names=['air']
pri=lambda k:0 if k in('bas','haut','trappe','joue_d','joue_g') else 2 if k in('pi5','batterie','carte') else 1
F=np.zeros(n,np.float32)
off=[(a,b) for a in(-.33,.01,.34) for b in(-.32,.02,.33)]
Ze=lo[2]+H*np.arange(n[2]+1)
for k in sorted((k for k in M if not k.startswith(SK)),key=pri):
    t=M[k];b=t.bounds
    I=[np.where((A>b[0][i]-H/2)&(A<b[1][i]+H/2))[0] for i,A in enumerate((X,Y,Z))]
    if any(len(i)==0 for i in I):continue
    f=np.zeros((len(I[0]),len(I[1]),n[2]),np.float32)
    for oa,ob in off:
        P=np.array([[X[i]+oa*H,Y[j]+ob*H,b[0][2]-5] for i in I[0] for j in I[1]])
        for c0 in range(0,len(P),400):
            q=P[c0:c0+400];l,r,_=t.ray.intersects_location(q,np.tile([0,0,1.],(len(q),1)))
            for c in np.unique(r):
                z=np.unique(np.sort(l[r==c,2]).round(4))
                for u,v in zip(z[0:-1:2],z[1::2]):f[(c+c0)//len(I[1]),(c+c0)%len(I[1])]+=np.clip((np.minimum(Ze[1:],v)-np.maximum(Ze[:-1],u))/H,0,1)/len(off)
    I[2]=np.arange(n[2]);g=np.stack(np.meshgrid(*I,indexing='ij'),-1).reshape(-1,3);f=f.reshape(-1)
    names.append(k);w=tuple(g.T);cur=F[w]
    s=(f>=.42)&(f>=cur*.8) if k not in('bas','haut','trappe','joue_d','joue_g') else (f>=.3)
    q=g[s];V[tuple(q.T)]=len(names)-1;F[tuple(q.T)]=f[s];print(k,flush=True,*(s.sum(),round(s.sum()*H**3/1000,1),'cm3',round(abs(t.volume)/1000,1)))
import json;np.savez('build/th/vox.npz',V=V,lo=lo,H=H);json.dump(names,open('build/th/names.json','w'))
