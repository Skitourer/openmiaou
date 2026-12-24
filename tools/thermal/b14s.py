import sys
from sim14 import *
k=sys.argv[1];VF=[grille,bas_,gauche_];XF=(25.,-6.5,169.)
CH=dict(pi=4.,buck=.5,carte=.3,bat=.5,servo=.05,moteur=.05,charge=2.);OF=dict(pi=0.,buck=0.,carte=.02,bat=.5,servo=0.,moteur=0.,charge=1.5);B=(-59.,-53.,-14,14,122,153)
VFB=(29.5,64,-21.5,8.5,154,184)
C={'A14':lambda:case(NORMAL,[grille],k,Qf=.3e-3,tavg=35,T0=19),
'V14':lambda:case(NORMAL,[grille,bas_,gauche_,(lambda X,Y,Z:(Z>156)&(Z<182)&(X>34)&(Y>-21)&(Y<9),.5)],k,Qf=.3e-3,tavg=30,T0=14),
'F14':lambda:case(NORMAL,VF,k,Qf=.3e-3,tavg=20,T0=8,Qx=.6e-3,xf=XF,ventilo=VFB),
'I14':lambda:case(FORT,VF,k,Qf=.5e-3,tavg=20,T0=12,Qx=.8e-3,xf=XF,ventilo=VFB),
'C14':lambda:case(CH,VF,k,Qf=.3e-3,tavg=20,T0=7,Qx=.6e-3,xf=XF,ventilo=VFB,charger=True,chbox=B),
'D14':lambda:case(OF,VF,k,Qf=0.,tavg=35,T0=4,charger=True,chbox=B),
'W14':lambda:case(FORT,VF+[(lambda X,Y,Z:(Z>156)&(Z<182)&(X>34)&(Y>-21)&(Y<9),.5)],k,Qf=.5e-3,tavg=25,T0=22)}
CH2=dict(CH,charge=.6);OF2=dict(OF,charge=.6)
C['S14']=lambda:case(CH2,VF,k,Qf=.3e-3,tavg=20,T0=6,Qx=.6e-3,xf=XF,ventilo=VFB,charger=True,chbox=B)
C['L14']=lambda:case(OF2,VF,k,Qf=0.,tavg=35,T0=3,charger=True,chbox=B)
if len(sys.argv)>2:
    m=(X>B[0])&(X<B[1])&(Y>B[2])&(Y<B[3])&(Z>B[4])&(Z<B[5]);sh=np.isin(V,SHELL)
    print('module',m.sum(),'libres',(m&(V==0)&~out).sum(),'occupe par',{NM[q] for q in V[m]})
    from scipy.ndimage import distance_transform_edt as D
    print('distance module-coque mm',D(~sh)[m].min()*H-H, 'fan', [NM[q] for q in np.unique(V[(np.abs(X-XF[0]-1.2)<2.5)&(np.hypot(Y-XF[1],Z-XF[2])<14)])],out[(np.abs(X-XF[0]-1.2)<2.5)&(np.hypot(Y-XF[1],Z-XF[2])<14)].mean())
else:print(k,json.dumps(C[k](),ensure_ascii=False))
