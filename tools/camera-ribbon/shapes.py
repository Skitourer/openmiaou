import sys;sys.path[:0]=['build/nap'];import chk,body,numpy as np,pickle
p=chk.R[0];n=len(p);ds=np.linalg.norm(np.diff(p,axis=0),axis=1).mean();v=np.diff(p,axis=0)
sm=(np.arange(n-1)+.5)*ds
tF=np.unwrap(np.arctan2(v[:,1],v[:,0]));V=np.full(n-1,np.pi/2);print('fin',np.degrees(tF[[0,-1]]),'ds',ds)
b=lambda s,a,l:np.where((s>a)&(s<a+l),np.sin(np.pi*(s-a)/l)**2,0)
A=V-.354*b(sm,0,48);Cc=A+.77*b(sm,85,40)
PF,TF,CF=chk.full(0);nb=len(chk.P)-1;a0=np.arctan2(chk.C[-1][0],chk.C[-1][1]);xF=PF[nb:,0]
def shape(th,k):
    q=np.r_[p[:1],p[:1]+np.cumsum(np.c_[np.cos(th),np.sin(th)]*ds,0)]
    x=-9.5+k*(xF+9.5);w=np.clip(np.arange(n)/22,0,1);ang=a0*(1-k*(3*w**2-2*w**3))
    Q=np.c_[x,q];t=np.gradient(Q,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]
    c=np.c_[0*x,t[:,2],-t[:,1]];cz=np.c_[np.sin(ang),np.cos(ang),0*ang]
    c=np.where((np.arange(n)[:,None]<24)|(k<1),cz,c);c-=t*(c*t).sum(1)[:,None];c/=np.linalg.norm(c,axis=1)[:,None]
    return np.r_[chk.P[:-1],Q],np.r_[chk.T[:-1],t],np.r_[chk.C[:-1],c]
wf=chk.wf();S={}
for i in range(8):u=i/7;S[f'nappe_a{i}']=shape(V+(A-V)*u,u)
for i in range(8):S[f'nappe_c{i}']=shape(A+(Cc-A)*i/7,1)
for i in range(16):S[f'nappe_f{i}']=shape(Cc+(tF-Cc)*i/15,1)
L=[]
for k,s in S.items():
    m=body.mesh(s,wf,.3)
    for d in('build/s19','build/s19s'):m.export(f'{d}/{k}.stl')
    L.append((k,m.bounds))
for f,o,out in(('build/nap/bodies_r.txt',0,'build/nap/br.txt'),('build/nap/bodies_s.txt',-10,'build/nap/bs.txt')):
    t=open(f).read().rstrip('\n')+'\n'
    for k,(a,b_) in L:t+=f'"{k}": about x {a[0]:.3f}..{b_[0]:.3f}, y {a[1]:.3f}..{b_[1]:.3f}, z {a[2]+o:.3f}..{b_[2]+o:.3f} mm, 1 mm3\n'
    open(out,'w').write(t)
print(L[7][1].round(1).tolist(),L[15][1].round(1).tolist(),L[-1][1].round(1).tolist())
