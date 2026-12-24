# pendule inversé sur roues, moteur DDSM210 : boucle de vitesse (consigne 0,1 tr/min) ou boucle ouverte
import numpy as np,re,itertools
t=open('build/a16/bodies.txt').read()
M=0;S=np.zeros(3);I=0;mw=0;rows=[]
for l in t.splitlines():
    m=re.match(r'"(\w+)": about x ([-\d.]+)\.\.([-\d.]+), y ([-\d.]+)\.\.([-\d.]+), z ([-\d.]+)\.\.([-\d.]+) mm, ([\d.]+) mm3(?:, ([\d.]+) (g|kg))?',l)
    if m:
        b=list(map(float,m.groups()[1:7]));g=float(m[9] or 0)*(1000 if m[10]=='kg' else 1)
        rows.append((m[1],g,((b[0]+b[1])/2,(b[2]+b[3])/2,(b[4]+b[5])/2),b))
body=[r for r in rows if not re.match('roue|pneu|cabochon|moteur_[dg]',r[0])];wh=[r for r in rows if re.match('roue|pneu|cabochon|moteur_[dg]',r[0])]
m=sum(r[1] for r in body)/1e3;zc=sum(r[1]*r[2][2] for r in body)/1e3/m;L=(zc-70)/1e3
J=sum(r[1]/1e3*(((r[2][2]-zc)/1e3)**2+(r[2][1]/1e3)**2) for r in body)*1.25
mw=sum(r[1] for r in wh)/1e3;R=.07;Jw=.5*mw*.053**2
print(f'corps {m:.2f} kg, CdG {L*1e3:.0f} mm au-dessus de l\'axe, J {J:.4f}, roues {mw:.2f} kg')
def sim(mode,fs,delay,tau,T=8,push=0,th0=0,kerr=1,mk=1,seed=0,cap=.85,noise=.05):
    rng=np.random.default_rng(seed);dt=5e-4;g=9.81;mm=m*mk;JJ=J*mk
    x=v=0;th=np.radians(th0);w=0;n=int(1/fs/dt);q=[0]*(int(delay/dt)+1);cmd=0;vc=0;integ=0
    kt=.23;Rm=14.4*kt/ (.85) if 0 else 14.4/ (.85/.23);ke=60/(2*np.pi*14)
    H=[];ei=0
    for i in range(int(T/dt)):
        F=push if 1<i*dt<1.1 else 0
        if i%n==0:
            a=th+np.radians(rng.normal(0,noise)+.0);wd=w+np.radians(rng.normal(0,.3))
            phid=(v/R)+0; vm=round(((v/R)-w)*60/2/np.pi*10)/10*2*np.pi/60*R + w*R
            ei+=(x-0)/fs
            # retour d'état : couple total voulu
            acc=G[0]*a+G[1]*wd+G[2]*x+G[3]*vm
            if mode=='vitesse':
                vc=np.clip(vc+acc/fs,-1.25,1.25);u=round((vc/R-w)*60/2/np.pi*10)/10*2*np.pi/60
            else:
                tq=np.clip(acc*Kt,-2*cap,2*cap);wr=v/R-w;u=np.clip(tq/2/kt*Rm+ke*wr,-14.4,14.4)
            cmd=u
        q.append(cmd);c=q.pop(0);wr=v/R-w
        if mode=='vitesse':
            # boucle interne PI du moteur, constante de temps tau, couple limité
            e=c-wr;integ=np.clip(integ+e*dt*KI/tau,-cap,cap);tau_m=2*np.clip(KP/tau*e+integ,-cap,cap)
        else: tau_m=2*np.clip((c-ke*wr)/Rm*kt,-cap,cap)
        A=np.array([[mm+mw+Jw/R**2,mm*L*np.cos(th)],[mm*L*np.cos(th),JJ+mm*L*L]])
        b=np.array([tau_m/R+mm*L*w*w*np.sin(th)+F,mm*g*L*np.sin(th)-tau_m+F*L*2])
        xa,wa=np.linalg.solve(A,b);v+=xa*dt;w+=wa*dt;x+=v*dt;th+=w*dt
        H.append((th,x,tau_m/2))
        if abs(th)>np.radians(40): return None
    H=np.array(H);return np.degrees(abs(H[:,0]).max()),abs(H[:,1]).max(),np.degrees(H[-4000:,0].std()),abs(H[:,2]).max(),np.sqrt((H[-4000:,2]**2).mean())
# commande par accélération : xdd voulu ; LQR sur (th,w,x,v)
from scipy.linalg import solve_discrete_are
Je=J+m*L*L
def lqr(Q,r,fs=200):
    A=np.array([[0,1,0,0],[m*9.81*L/Je,0,0,0],[0,0,0,1],[0,0,0,0]]);B=np.array([[0],[-m*L/Je],[0],[1.]]);d=1/fs
    Ad=np.eye(4)+A*d+A@A*d*d/2;Bd=B*d+A@B*d*d/2;P=solve_discrete_are(Ad,Bd,np.diag(Q),np.array([[r]]))
    return -np.linalg.solve(r+Bd.T@P@Bd,Bd.T@P@Ad)[0]
G=lqr([200,1,8,4],.6);print('gains',G.round(1));KP=.03*1.;KI=.1
Kt=(m+mw)*R
if __name__=='__main__':
    for mode in('vitesse','ouverte'):
        for fs,dl in((200,.005),(100,.01),(100,.02),(50,.02)):
            for tau in((.02,.05,.1) if mode=='vitesse' else (0.02,)):
                r=[sim(mode,fs,dl,tau,T=5,**k) for k in(dict(),dict(th0=6),dict(push=8),dict(push=8,mk=1.25))]
                print(mode,fs,'Hz retard',dl*1e3,'ms moteur',tau*1e3,'ms :',' | '.join('CHUTE' if q is None else f'{q[0]:.1f}° {q[1]*100:.0f}cm osc {q[2]:.2f}° pic {q[3]:.2f}Nm' for q in r))
