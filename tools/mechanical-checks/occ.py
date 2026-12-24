import sys;from pos import *
src,ax,v,x0,x1,y0,y1,st=sys.argv[1],sys.argv[2],float(sys.argv[3]),*map(float,sys.argv[4:9])
M=all_(src,'bas$|haut$|coque|masque|crane|oreille|iris|oeil|bout|patin|etrier|cou|truffe|cabochon|pneu|roue');A={'x':(1,2,0),'y':(0,2,1),'z':(0,1,2)}[ax]
X=np.arange(x0,x1,st);Y=np.arange(y1,y0,-st)*1.0
P=np.zeros((len(X)*len(Y),3));g=np.array([(a,b) for b in Y for a in X]);P[:,A[0]]=g[:,0];P[:,A[1]]=g[:,1];P[:,A[2]]=v+.013
G=np.full(len(P),'.',object);leg={};sy=iter('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz')
for n,t in M.items():
    if (t.bounds[1][A[2]]<v)|(t.bounds[0][A[2]]>v):continue
    s=np.all((P>=t.bounds[0]-.01)&(P<=t.bounds[1]+.01),1)
    if not s.any():continue
    c=t.contains(P[s])
    if c.any(): leg[n]=next(sy);i=np.where(s)[0][c];G[i]=leg[n]
G=G.reshape(len(Y),-1)
print(leg);print('col0=',x0)
for y,r in zip(Y,G):print(f'{y:6.1f}',''.join(r))
