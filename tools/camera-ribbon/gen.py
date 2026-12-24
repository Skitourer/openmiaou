import sys;sys.path[:0]=['build/nap'];import chk,numpy as np,re,subprocess,os,shutil
src=open('build/nap/chk.py').read()
P,T,C=chk.full(0);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
w=np.interp(s,[0,s[-1]-23,s[-1]-20.5,s[-1]],[11.5,11.5,16,16])
keep=[0];acc=0
for i in range(1,len(P)-1):
    acc=np.degrees(np.arccos(np.clip(C[keep[-1]]@C[i],-1,1)))
    if acc>9 or s[i]-s[keep[-1]]>12 or any(abs(s[i]-v)<1.1 and abs(s[keep[-1]]-v)>1.1 for v in(s[-1]-23,s[-1]-20.5)):keep.append(i)
if s[-1]-s[keep[-1]]<1.5:keep.pop()
keep.append(len(P)-1);print('stations',len(keep),'longueur visible',s[-1].round(1))
W=np.cross(T,C);W/=np.linalg.norm(W,axis=1)[:,None];t=.3;S=[]
for i in keep:
    c=[P[i]+a*W[i]*w[i]/2+b*C[i]*t/2-[0,0,10] for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
    S.append('['+', '.join('[%.2f, %.2f, %.2f]'%tuple(q) for q in (c[0],c[0],c[1],c[1],c[2],c[2],c[3],c[3],c[0],c[0]))+']')
nap='''partdown 2
part "Nappe de la caméra (une seule pièce, 300 mm)" {
  material "Polyimide" (density: 0.0014 g/mm3)
  color "#e9e4d6"
  bought
  // rough: nappe standard-mini de 300 mm, d'un seul tenant : 11,5 mm côté Pi, 16 mm sur les derniers 25 mm côté caméra
  // Contacts vers les prises réseau sur le Pi, vers la carte sur la caméra ; un seul pli doux ; tracé tête droite
  strip = sew(['''+'['+',\n    '.join(S)+''']])
  frame home = place(origin: [0, 0, -10], z: [0, 0, 1])
}
'''
wires='''partdown 2
part "Câble du cou (7 fils, d'un seul tenant)" {
  material "TPU 95A"
  color "#e08a2e"
  bought
  // rough: de l'étagère à la carte de tête, derrière la nappe ; 3 fils s'arrêtent au servo de tête
  run = sculpt([limb([[-24, 9.6, 167.3], [-22.5, 12.5, 169], [-17.4, 9, 172.5], [-17.4, -8, 174], [-13, -14.6, 178], [-6, -15.4, 184], [-1, -14.8, 191], [0, -14.4, 200], [0, -14.4, 215], [0, -14.4, 237]], d: [3, 3, 3, 3, 3, [6, 2.4, 3], [8, 2, 3], [8, 2, 3], [8, 2, 3], [6, 2, 3]]),
    limb([[0, -14.4, 236], [4.5, -14.8, 241], [10, -16.6, 246.5], [12.4, -18.4, 253], [12, -18.6, 259], [8.5, -16.4, 265], [4.8, -14.6, 270], [4, -13.7, 272.5]], d: 2.6)], detail: 0.6)
  frame home = place(origin: [0, 0, -10], z: [0, 0, 1])
}
'''
bus=open('build/ch18/bus_servo_tete.part.txt').read()
bus=re.sub(r'limb\(\[\[.*?\]\], d: 2.2\)','limb([[-3.5, -14.4, 193], [-9, -15, 199.5], [-16, -16.5, 203], [-22, -14.5, 203.5], [-24, -8, 202.3], [-19.5, -5.2, 202]], d: 2.2)',bus)
c=C[len(chk.P)];c=np.array([c[0],c[1]])/np.hypot(c[0],c[1]);d=np.array([c[1],-c[0]]);O=np.array([-9.5,-26])
def q(a,b,u,v):return '['+', '.join('[%.2f, %.2f]'%tuple(O+d*x+c*y) for x,y in((a,u),(b,u),(b,v),(a,v)))+']'
comb=f'''  // Peigne de la nappe caméra : elle s'y glisse par la droite, le bossage du bout la garde ; le cou ne tire pas sur la prise du Pi
  sketch comb_plan on xy(125.6) {{ comb = polygon({q(-12.2,8.9,-3.2,-.8)}) + polygon({q(-10.6,8.9,.8,3.2)}) + polygon({q(-12.2,-8.7,-3.2,3.2)}) + polygon({q(8.1,8.9,-.9,-.3)}) }}
  comb = extrude(comb_plan, 3.2)
'''
for a,b in(('ch18','ch19'),('stand18','stand19')):
    A,B='build/'+a,'build/'+b
    if not os.path.exists(B):shutil.copytree(A,B)
    for f in('nappe_camera_cou','nappe_camera_tete','faisceau_cou_cou','faisceau_cou_tete'):
        if os.path.exists(f'{B}/{f}.part.txt'):os.remove(f'{B}/{f}.part.txt')
    open(B+'/nappe_camera.part.txt','w').write(nap);open(B+'/fils_cou.part.txt','w').write(wires);open(B+'/bus_servo_tete.part.txt','w').write(bus)
    e=open(A+'/etagere.part.txt').read();e=e.replace('  // Dégagement au-dessus des prises USB\n',comb+'  // Dégagement au-dessus des prises USB\n');assert 'comb_plan' in e;open(B+'/etagere.part.txt','w').write(e)
    m=open(A+'/main.asm.txt').read().split('\n');m=[l for l in m if not re.search(r'nappe_camera_(cou|tete)|faisceau_cou_(cou|tete)',l)];open(B+'/main.asm.txt','w').write('\n'.join(m))
