import numpy as np,json
from scipy.ndimage import binary_dilation as dil
src=open('build/th/sim.py').read().split('KM={')[0];exec(src)
S=7/6;H=2.5;V0=V;out0=out;lo0=lo
lo=np.array([-90.,-90,25]);hi=np.array([90.,110,235]);n=np.round((hi-lo)/H).astype(int);off=np.round((lo0-lo)/H).astype(int)
X1,Y1,Z1=np.meshgrid(*[lo[i]+H*(np.arange(n[i])+.5) for i in range(3)],indexing='ij')
X,Y,Z=X1/S,Y1/S,28+(Z1-28)/S;R=np.hypot(X,Y)
out=(Z<28)|(Z>172)|(np.abs(X)>58)|(R>np.nan_to_num(prof(Z),nan=0))
sh=(np.hypot(Y+32,Z-90)<17)|poly(Y,Z,[[-32,90],[-16.99,97.98],[-59.24,177.45],[-135.92,150.],[-152.,90.],[-135.92,30.],[-53.08,.87],[-16.47,83.09]])
out|=(np.abs(X)>45.5)&sh
out|=np.hypot(Y-50,Z-70)<27.8
out|=poly(Y,Z,[[50,70],[63,22],[90,30],[100,70],[90,112],[66,112]])
N=np.zeros(n,V.dtype)
b=dil(out,np.ones((3,3,1),bool))|dil(out);w=b&~out
hot=w&(Z1<33); N[w]=NM.index('haut');N[w&(Y1<0)]=NM.index('bas');N[hot]=NM.index('trappe')
def sf(k):
    if k in('haut','bas','trappe','joue_d','joue_g','air'):return None
    if k in('moteur_d','moteur_fixe_d','platine_d','roue_d','pneu_d'):return(3,0,0)
    if k in('moteur_g','moteur_fixe_g','platine_g','roue_g','pneu_g'):return(-3,0,0)
    if k in('hanche','servo_bascule','moyeu_queue','rondelle_biellette','axe_hanche_d','axe_hanche_g'):return(0,3,3)
    if k in('servo_cou','bride_cou','cou','collier','connecteur_cou','etagere'):return(0,0,10)
    if k in('haut_parleur','berceau_hp','barre_hp'):return(0,-3,6)
    if k in('capteur_distance','support_capteur','porte_prises','usb_c') or k.startswith('contact'):return(0,-3,1)
    if k in('platine_boutons','interrupteur','poussoir'):return(0,3,6)
    return(0,0,0)
for i,k in enumerate(NM):
    s=sf(k)
    if s is None:continue
    q=np.argwhere(V0==i)+off+np.array(s);q=q[((q>=0)&(q<n)).all(1)];t=tuple(q.T);m=~w[t]|(k in('cou','collier'));t=tuple(q[m].T);N[t]=i
    if k.startswith('servo') or k in('pi5','batterie','carte'):print(k,(V0==i).sum(),(N==i).sum(),out[t].mean().round(2))
np.savez('build/th/vox35.npz',V=N,lo=lo,H=H,out=out)
air=~out&(N==0);print('air interieur L',air.sum()*H**3/1e6,'avant',((~out0)&(V0==0)).sum()*H**3/1e6)
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
f,a=plt.subplots(1,2,figsize=(11,6));i=int((2-lo[0])/H);j=int((-6-lo[1])/H)
a[0].imshow(np.where(out[i]&(N[i]==0),-20,N[i]).T,origin='lower');a[1].imshow(np.where(out[:,j]&(N[:,j]==0),-20,N[:,j]).T,origin='lower');plt.savefig('build/th/v35.png')
