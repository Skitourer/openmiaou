import numpy as np,json,sys,time
from numba import njit,prange
from scipy.interpolate import PchipInterpolator
d=np.load('build/th/vox.npz');V=d['V'];lo=d['lo'];H=float(d['H']);NM=json.load(open('build/th/names.json'));n=V.shape
X,Y,Z=np.meshgrid(*[lo[i]+H*(np.arange(n[i])+.5) for i in range(3)],indexing='ij');R=np.hypot(X,Y)
name=np.array(NM,object)
prof=PchipInterpolator([28,45,82,122,156.5,175],[38,56,64,58,46.5,35],extrapolate=False)
SHELL=[NM.index(k) for k in('bas','haut','trappe','joue_d','joue_g')]
def poly(px,py,P):
    c=np.zeros(px.shape,bool);j=len(P)-1
    for i in range(len(P)):
        a,b=P[i],P[j];s=((a[1]>py)!=(b[1]>py));t=(b[0]-a[0])*(py-a[1])/((b[1]-a[1]) or 1e-9)+a[0];c^=s&(px<t);j=i
    return c
out=(Z<28)|(Z>172)|(np.abs(X)>58)|(R>np.nan_to_num(prof(Z),nan=0))
sh=(np.hypot(Y+32,Z-90)<17)|poly(Y,Z,[[-32,90],[-16.99,97.98],[-59.24,177.45],[-135.92,150.],[-152.,90.],[-135.92,30.],[-53.08,.87],[-16.47,83.09]])
out|=(np.abs(X)>45.5)&sh
out|=np.hypot(Y-50,Z-70)<27.8
out|=poly(Y,Z,[[50,70],[63,22],[90,30],[100,70],[90,112],[66,112]])
KM={'pi5':4.,'carte':4.,'reglette':4.,'ampli':4.,'extension':2.,'batterie':1.5}
def kof(k):
    if k in KM:return KM[k]
    if k.startswith(('servo','moteur')):return 3.
    if k.startswith('pneu'):return .2
    return .16
@njit(fastmath=True,cache=True)
def run(ft,fu,fv,fw,su,sv,sw,Gx,Gy,Gz,C,Q,src,T,U,Vv,W,p,H,steps,cool,intk,outl,Qf,UA,mrtA,buoy,nu,tavg):
    nx,ny,nz=T.shape;rho=1.17;cp=1006.;g=9.81/300.;t=0.;h3=H*H*H;Tin=0.;Tc=0.;nin=intk.sum();nout=outl.sum();ncool=cool.sum()
    Tm=0.;SA=mrtA.sum();TS=np.zeros_like(T);US=np.zeros_like(T);VS=np.zeros_like(T);WS=np.zeros_like(T);tw=0.
    dT=np.zeros_like(T);nu_=nu;hist=[];Un=U.copy();Vn=Vv.copy();Wn=W.copy();dt=1e-3
    for it in range(steps):
        if it%5==0:
            m=1e-3
            for i in range(nx+1):
                for j in range(ny):
                    for k in range(nz):m=max(m,abs(U[i,j,k]))
            for i in range(nx):
                for j in range(ny+1):
                    for k in range(nz):m=max(m,abs(Vv[i,j,k]))
            for i in range(nx):
                for j in range(ny):
                    for k in range(nz+1):m=max(m,abs(W[i,j,k]))
            dt=min(.45*H/m,2e-3,H*H/(6.5*3e-5))
        # quantité de mouvement (amont)
        for i in range(1,nx):
            for j in range(1,ny-1):
                for k in range(1,nz-1):
                    if fu[i,j,k]==0:Un[i,j,k]=0.;continue
                    u=U[i,j,k];v=.25*(Vv[i-1,j,k]+Vv[i,j,k]+Vv[i-1,j+1,k]+Vv[i,j+1,k]);w=.25*(W[i-1,j,k]+W[i,j,k]+W[i-1,j,k+1]+W[i,j,k+1])
                    a=u*((u-U[i-1,j,k]) if u>0 else (U[i+1,j,k]-u))+v*((u-U[i,j-1,k]) if v>0 else (U[i,j+1,k]-u))+w*((u-U[i,j,k-1]) if w>0 else (U[i,j,k+1]-u))
                    l=U[i-1,j,k]+U[i+1,j,k]+U[i,j-1,k]+U[i,j+1,k]+U[i,j,k-1]+U[i,j,k+1]-6*u
                    Un[i,j,k]=(u+dt*(-a/H+nu*l/H/H))/(1+dt*su[i,j,k]*abs(u))
        for i in range(1,nx-1):
            for j in range(1,ny):
                for k in range(1,nz-1):
                    if fv[i,j,k]==0:Vn[i,j,k]=0.;continue
                    v=Vv[i,j,k];u=.25*(U[i,j-1,k]+U[i,j,k]+U[i+1,j-1,k]+U[i+1,j,k]);w=.25*(W[i,j-1,k]+W[i,j,k]+W[i,j-1,k+1]+W[i,j,k+1])
                    a=u*((v-Vv[i-1,j,k]) if u>0 else (Vv[i+1,j,k]-v))+v*((v-Vv[i,j-1,k]) if v>0 else (Vv[i,j+1,k]-v))+w*((v-Vv[i,j,k-1]) if w>0 else (Vv[i,j,k+1]-v))
                    l=Vv[i-1,j,k]+Vv[i+1,j,k]+Vv[i,j-1,k]+Vv[i,j+1,k]+Vv[i,j,k-1]+Vv[i,j,k+1]-6*v
                    Vn[i,j,k]=(v+dt*(-a/H+nu*l/H/H))/(1+dt*sv[i,j,k]*abs(v))
        for i in range(1,nx-1):
            for j in range(1,ny-1):
                for k in range(1,nz):
                    if fw[i,j,k]==0:Wn[i,j,k]=0.;continue
                    w=W[i,j,k];u=.25*(U[i,j,k-1]+U[i,j,k]+U[i+1,j,k-1]+U[i+1,j,k]);v=.25*(Vv[i,j,k-1]+Vv[i,j,k]+Vv[i,j+1,k-1]+Vv[i,j+1,k])
                    a=u*((w-W[i-1,j,k]) if u>0 else (W[i+1,j,k]-w))+v*((w-W[i,j-1,k]) if v>0 else (W[i,j+1,k]-w))+w*((w-W[i,j,k-1]) if w>0 else (W[i,j,k+1]-w))
                    l=W[i-1,j,k]+W[i+1,j,k]+W[i,j-1,k]+W[i,j+1,k]+W[i,j,k-1]+W[i,j,k+1]-6*w
                    b=.5*((T[i,j,k-1] if ft[i,j,k-1]==1 else 0.)+(T[i,j,k] if ft[i,j,k]==1 else 0.))
                    Wn[i,j,k]=(w+dt*(-a/H+nu*l/H/H+g*b*buoy))/(1+dt*sw[i,j,k]*abs(w))
        # pression : p en m2/s2 x dt
        for s in range(14 if it>200 else 80):
            for c in range(2):
                for i in range(1,nx-1):
                    for j in range(1,ny-1):
                        for k in range(1+((i+j+c)&1),nz-1,2):
                            if ft[i,j,k]!=1:continue
                            a1=fu[i,j,k];a2=fu[i+1,j,k];a3=fv[i,j,k];a4=fv[i,j+1,k];a5=fw[i,j,k];a6=fw[i,j,k+1];N=a1+a2+a3+a4+a5+a6
                            if N==0:continue
                            dv=(Un[i+1,j,k]-Un[i,j,k]+Vn[i,j+1,k]-Vn[i,j,k]+Wn[i,j,k+1]-Wn[i,j,k])*H-src[i,j,k]*H*H
                            r=(a1*p[i-1,j,k]+a2*p[i+1,j,k]+a3*p[i,j-1,k]+a4*p[i,j+1,k]+a5*p[i,j,k-1]+a6*p[i,j,k+1]-dv)/N
                            p[i,j,k]+=1.75*(r-p[i,j,k])
        for i in range(1,nx):
            for j in range(1,ny-1):
                for k in range(1,nz-1):U[i,j,k]=Un[i,j,k]-fu[i,j,k]*(p[i,j,k]-p[i-1,j,k])/H
        for i in range(1,nx-1):
            for j in range(1,ny):
                for k in range(1,nz-1):Vv[i,j,k]=Vn[i,j,k]-fv[i,j,k]*(p[i,j,k]-p[i,j-1,k])/H
        for i in range(1,nx-1):
            for j in range(1,ny-1):
                for k in range(1,nz):W[i,j,k]=Wn[i,j,k]-fw[i,j,k]*(p[i,j,k]-p[i,j,k-1])/H
        # chaleur
        Tin=0.;Tc=0.;
        for i in range(nx):
            for j in range(ny):
                for k in range(nz):
                    if intk[i,j,k]:Tin+=T[i,j,k]
                    if cool[i,j,k]:Tc+=T[i,j,k]
        Tin/=max(1,nin);Tc/=ncool
        qx=UA*(Tc-Tin);Tout=Tin+(qx/(rho*cp*Qf) if Qf>0 else 0.)
        num=0.
        for i in range(1,nx-1):
            for j in range(1,ny-1):
                for k in range(1,nz-1):
                    f=ft[i,j,k]
                    if f==2:continue
                    Tk=T[i,j,k];q=Q[i,j,k]
                    q+=Gx[i,j,k]*(T[i-1,j,k]-Tk)+Gx[i+1,j,k]*(T[i+1,j,k]-Tk)+Gy[i,j,k]*(T[i,j-1,k]-Tk)+Gy[i,j+1,k]*(T[i,j+1,k]-Tk)+Gz[i,j,k]*(T[i,j,k-1]-Tk)+Gz[i,j,k+1]*(T[i,j,k+1]-Tk)
                    if f==1:
                        e=0.
                        u=U[i,j,k];
                        if u>0:e+=u*(T[i-1,j,k]-Tk)
                        u=-U[i+1,j,k]
                        if u>0:e+=u*(T[i+1,j,k]-Tk)
                        u=Vv[i,j,k]
                        if u>0:e+=u*(T[i,j-1,k]-Tk)
                        u=-Vv[i,j+1,k]
                        if u>0:e+=u*(T[i,j+1,k]-Tk)
                        u=W[i,j,k]
                        if u>0:e+=u*(T[i,j,k-1]-Tk)
                        u=-W[i,j,k+1]
                        if u>0:e+=u*(T[i,j,k+1]-Tk)
                        if src[i,j,k]>0:e+=src[i,j,k]*H*(Tout-Tk)
                        q+=e*rho*cp*H*H
                    else:
                        if mrtA[i,j,k]>0:q+=5.6*mrtA[i,j,k]*(Tm-Tk);num+=mrtA[i,j,k]*Tk
                        if cool[i,j,k]:q-=qx/ncool
                    dT[i,j,k]=q*dt/C[i,j,k]
        for i in range(1,nx-1):
            for j in range(1,ny-1):
                for k in range(1,nz-1):
                    if ft[i,j,k]!=2:T[i,j,k]+=dT[i,j,k]
        Tm=num/SA;t+=dt
        if t>tavg:
            tw+=dt
            for i in range(nx):
                for j in range(ny):
                    for k in range(nz):TS[i,j,k]+=T[i,j,k]*dt;US[i,j,k]+=.5*(U[i,j,k]+U[i+1,j,k])*dt;VS[i,j,k]+=.5*(Vv[i,j,k]+Vv[i,j+1,k])*dt;WS[i,j,k]+=.5*(W[i,j,k]+W[i,j,k+1])*dt
        if it%500==0:hist.append((t,Tin,Tc,Tm))
        if t>tavg*1.6:break
    return TS/max(tw,1e-9),US/max(tw,1e-9),VS/max(tw,1e-9),WS/max(tw,1e-9),t,Tin,Tc,Tm,hist
def case(P,vents,tag,Qf=.3e-3,tavg=25.,hout=9.,UA=.35,steps=10**7,kplast=1.,charger=False,T0=15.,Qx=0.,xf=(-34.,2.,141.),chbox=(-35,-27,8,35,62,100),ventilo=None):
    """P: puissances ; vents: liste (masque sur centres, taux d'ouverture)"""
    Vc=V.copy();solid=Vc>0
    ch=(X>chbox[0])&(X<chbox[1])&(Y>chbox[2])&(Y<chbox[3])&(Z>chbox[4])&(Z<chbox[5])
    vm=np.zeros(n);
    for f,s in vents:
        m=f(X,Y,Z);car=m&np.isin(Vc,SHELL);Vc[car]=0;vm[m]=s
    chm=ch&(Vc==0)&~out if charger else np.zeros(n,bool)
    if ventilo is not None:chm=chm&False if False else chm
    vb=np.zeros(n,bool)
    if ventilo is not None:
        a=ventilo;vb=(X>a[0])&(X<a[1])&(Y>a[2])&(Y<a[3])&(Z>a[4])&(Z<a[5])&(Vc==0)&~out
    solid=(Vc>0)|chm|vb
    ft=np.where(solid,0,np.where(out,2,1)).astype(np.int8);ft[[0,-1]]=2;ft[:,[0,-1]]=2;ft[:,:,[0,-1]]=2
    k=np.array([.026]+[kof(q)*(kplast if kof(q)==.16 else 1) for q in NM[1:]])[Vc];k[chm]=3.;k[vb]=.2
    box=lambda a:(X>a[0])&(X<a[1])&(Y>a[2])&(Y<a[3])&(Z>a[4])&(Z<a[5])
    pi=Vc==NM.index('pi5');cool=pi&box((-17.5,21.5,-15,26,109.5,122));k[cool]=20.
    h=H*1e-3;A=h*h
    def faces(ax):
        a=[slice(None)]*3;b=[slice(None)]*3;a[ax]=slice(0,-1);b[ax]=slice(1,None);a=tuple(a);b=tuple(b)
        fa,fb,ka,kb=ft[a],ft[b],k[a],k[b]
        sa,sb=(np.where(fa==2,1/hout,h/2/ka),np.where(fb==2,1/hout,h/2/kb))
        seal=((fa==1)&(fb==2))|((fa==2)&(fb==1))
        G=A/(sa+sb+np.where(seal,.0026/.16,0));G[(fa==2)&(fb==2)]=0
        vv=np.maximum(vm[a],vm[b]);op=((fa==1)&(fb==1))|(seal&(vv>0));S=np.where(seal&(vv>0),.5*(1/(.62*np.maximum(vv,.01)))**2/h,0)
        G=np.where(seal&(vv>0),A*.026/h,G)
        sh=list(n);sh[ax]+=1;g=np.zeros(sh);o=np.zeros(sh);s=np.zeros(sh);c=[slice(None)]*3;c[ax]=slice(1,-1);c=tuple(c);g[c]=G;o[c]=op;s[c]=S;return o,s,g,seal&(vv>0)
    fu,su,Gx,_=faces(0);fv,sv,Gy,_=faces(1);fw,sw,Gz,_=faces(2)
    nv=(su>0).sum()+(sv>0).sum()+(sw>0).sum()
    Q=np.zeros(n);info={}
    def put(m,w,lab):
        assert m.sum()>0,lab;Q[m]+=w/m.sum();info[lab]=m
    put(cool,.7*P['pi'],'radiateur du Pi');put(pi&(Z<110),.3*P['pi'],'carte du Pi')
    ca=Vc==NM.index('carte');put(ca&box((4,23,-23,-1,65,76)),P['buck'],'convertisseur 5 V');put(ca&(Z<66),P['carte'],'carte maison')
    put(Vc==NM.index('batterie'),P['bat'],'batterie')
    for s in('servo_cou','servo_queue','servo_bascule','servo_patte_d','servo_patte_g'):put(Vc==NM.index(s),P['servo'],s)
    for s in('moteur_fixe_d','moteur_fixe_g'):put(Vc==NM.index(s),P['moteur'],s)
    if charger:put(chm,P['charge'],'module de charge')
    fl=ft==1;near=np.zeros(n,bool)
    from scipy.ndimage import binary_dilation as dil
    intk=fl&(np.hypot(X-2,Y-5.5)<13)&(Z>120.5)&(Z<123.5)
    ring=np.ones((3,3,1),bool);outl=fl&dil(cool,ring)&(Z>110)&(Z<120)
    if Qf<=0:intk&=False;outl&=False
    src=np.zeros(n);vc=h**3
    if Qf>0:src[intk]=-Qf/intk.sum()/vc;src[outl]=Qf/outl.sum()/vc
    if Qx>0:
        ex=fl&(np.abs(X-xf[0]-1.2)<2.5)&(np.hypot(Y-xf[1],Z-xf[2])<14);print('cellules extraction',ex.sum());src[ex]-=Qx/ex.sum()/vc
    fs=ft==0;cnt=np.zeros(n)
    for ax in range(3):
        for sg in(1,-1):cnt+=np.roll(fl,sg,ax)
    mrt=np.where(fs,cnt,0)*A
    Gs=Gx[:-1]+Gx[1:]+Gy[:,:-1]+Gy[:,1:]+Gz[:,:,:-1]+Gz[:,:,1:]+5.6*mrt+np.where(cool,UA/cool.sum(),0)
    C=np.where(fl,1.17*1006*vc,np.maximum(Gs*2e-3*1.4,1.17*1006*vc))
    z=lambda ax:np.zeros([n[i]+(i==ax) for i in range(3)])
    t0=time.time()
    T,U,Vv,W,t,Tin,Tc,Tm,hist=run(ft,fu,fv,fw,su,sv,sw,Gx,Gy,Gz,C,Q,src,np.where(ft==2,0.,T0),z(0),z(1),z(2),np.zeros(n),h,steps,cool,intk,outl,max(Qf,0.),UA if Qf>0 else 0.,mrt,1.,1.6e-5,tavg)
    # bilans
    ext=0
    for ax,G in((0,Gx),(1,Gy),(2,Gz)):
        a=[slice(None)]*3;b=[slice(None)]*3;a[ax]=slice(0,-1);b[ax]=slice(1,None);a=tuple(a);b=tuple(b);c=[slice(None)]*3;c[ax]=slice(1,-1);g=G[tuple(c)]
        ext+=(g*np.where((ft[b]==2)&(ft[a]!=2),T[a],0)+g*np.where((ft[a]==2)&(ft[b]!=2),T[b],0)).sum()
    r={'W total':round(Q.sum(),2),'W par les parois':round(ext,2),'t':round(t,1),'air entrée ventilateur':Tin,'air moyen':T[fl].mean(),'air bas':T[fl&(Z<85)].mean(),'air haut':T[fl&(Z>105)].mean()}
    for k_,m in info.items():r[k_]=T[m].mean();r[k_+' max']=T[m].max()
    r['puce Pi']=T[cool].mean()+3.5*.7*P['pi']
    pl=np.isin(Vc,[i for i,q in enumerate(NM) if i and kof(q)==.16 and not q.startswith(('pneu','roue'))])&fs
    r['plastique max']=T[pl].max();w=np.unravel_index(np.argmax(np.where(pl,T,-9)),n);r['plastique où']=(NM[Vc[w]],[float(q[w]) for q in(X,Y,Z)])
    s=np.isin(Vc,SHELL)&fs;r['coque max']=T[s].max();r['faces d\'aération']=int(nv);r['extraction W']=round(Q.sum()-ext,1);r['calcul s']=round(time.time()-t0)
    r['histoire']=[tuple(round(a,1) for a in q) for q in hist[::max(1,len(hist)//8)]]
    np.savez_compressed(f'build/th/{tag}.npz',T=T.astype('f4'),U=U.astype('f4'),Vv=Vv.astype('f4'),W=W.astype('f4'),ft=ft,Vc=Vc)
    r={a:(round(float(b),1) if isinstance(b,(float,np.floating)) else b) for a,b in r.items()};json.dump(r,open(f'build/th/{tag}.json','w'),ensure_ascii=False,indent=0);return r
grille=(lambda X,Y,Z:(np.hypot(X,Z-122)<14.5)&(Y<-30),.35)
NORMAL=dict(pi=5.5,buck=.8,carte=.4,bat=.3,servo=.4,moteur=.5)
FORT=dict(pi=9.,buck=1.3,carte=.6,bat=.6,servo=.8,moteur=1.)
CHARGE=dict(pi=4.,buck=.5,carte=.3,bat=.5,servo=.05,moteur=.05,charge=2.)

bas_=(lambda X,Y,Z:(Z>44)&(Z<58)&(np.abs(X)>28)&(Y<-18)&(Y>-50),.4)
haut_=(lambda X,Y,Z:(Z>132)&(Z<150)&(Y>15)&(np.abs(X)<42),.4)

gauche_=(lambda X,Y,Z:(Z>126)&(Z<152)&(X<-34)&(Y>-22)&(Y<6),.5)
VB=(30,50,-23,7,124,154);KW=dict(ventilo=VB,xf=(27.6,-8.,139.),chbox=(-39,-31,-9.5,15.5,130,160))
OFF=dict(pi=0.,buck=0.,carte=.02,bat=.5,servo=0.,moteur=0.,charge=1.5)
