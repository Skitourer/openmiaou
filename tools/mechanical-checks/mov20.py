import sys;sys.argv=['x','build/s20','build/a16/sb20.py'];exec(open('build/a16/asm15.py').read().split('if __name__')[0])
import re,scipy.spatial.transform as T
g=open('build/a16/genvis.py').read();exec(g[g.index('def car('):g.index('def slug')])
N=sorted({x for e in ST if e[0]!='mod' for x in e[3]}|{x for e in ST if e[0]=='put' for x in e[1]})
cab=re.compile('cable|fil_|fils|faisceau|nappe|bus_')
N=[n for n in N if n=='cable_extension' or not cab.match(n)]
for s in SC:
    if s['kind']:man['#I '+s['id']]=Mf.Manifold.cylinder(5.7,1.98,1.98,24).translate([0,0,-5.7]).transform((lambda d,x:np.c_[x,np.cross(d,x),d,np.array(s['p'])])(*(lambda d:(d,(lambda x:x/np.linalg.norm(x))(np.cross(d,[.3,.5,.8]))))(np.array(s['d']))))
    else:man['#'+s['id']]=solid(s)
G={}
for k in list(man):
    if k[0]=='#':G.setdefault(car(k[3:] if k.startswith('#I ') else k[1:]),[]).append(k)
P_={'hanche':['hanche','servo_bascule','rondelle_biellette'],'queue':['moyeu_queue','queue','bout','patin'],'biellette':['biellette'],'manivelle':['manivelle','bague_biellette'],
'cou':['cou','servo_tete','connecteur_cou'] ,'patte d':['patte_d'],'patte g':['patte_g'],'oreille d':['oreille_d','moyeu_d','insert_d'],'oreille g':['oreille_g','moyeu_g','insert_g'],
'roue d':['roue_d','pneu_d','cabochon_d','moteur_d'],'roue g':['roue_g','pneu_g','cabochon_g','moteur_g']}
HEAD='etrier servo_oreille_d servo_oreille_g carte_tete chassis_face camera oeil_d oeil_g masque truffe crane iris_d iris_g reflet_d reflet_g toucher_tete'.split()
P_['tete']=[h for h in HEAD if h in N]
u=set(sum(P_.values(),[]));P_['corps']=[n for n in N if n not in u and n!='contact_dock_c' or n=='contact_dock_c']
for k in P_:P_[k]=P_[k]+G.get(k,[])
CH={'squelette','manivelle','biellette','etrier','bride_servo_d','bride_servo_g','cadre','etagere','extension','cable_extension','reglette'}
def rot(o,ax,a):
    R=T.Rotation.from_rotvec(np.array(ax,float)/np.linalg.norm(ax)*np.radians(a)).as_matrix();o=np.array(o,float);return np.c_[R,o-R@o]
def I0():return np.eye(4)[:3]
def cas(j):
    t,mv,st=j;h={}
    M={n:get(n).transform(t[k]) for k in mv for n in P_[k]};F={n:get(n).transform(t[k]) if k in t else get(n) for k in st for n in P_[k]}
    Bm={n:np.array(m.bounding_box()) for n,m in M.items()};Bf={n:np.array(m.bounding_box()) for n,m in F.items()}
    for a in M:
        for b in F:
            if not(a[0]=='#' or b[0]=='#' or a in CH or b in CH):continue
            x,y=Bm[a],Bf[b]
            if (x[:3]>y[3:]).any() or (y[:3]>x[3:]).any():continue
            v=(M[a]^F[b]).volume()
            if v>.3:h[a+' / '+b]=round(v,1)
    return h
J=[]
hip=(0,58,80)
for a in np.arange(-12,34,5.):
    r=rot(hip,[1,0,0],a);m=rot((0,16,76.9),[1,0,0],a);pin=np.array([0,24.947,90.165]);d=m[:,:3]@pin+m[:,3]-pin;b=I0();b[:,3]=d
    J+=[(f'hanche {a}',({'hanche':r,'queue':r,'manivelle':m,'biellette':b},['hanche','queue','manivelle','biellette'],['corps'])),(f'biellette {a}',({'hanche':r,'queue':r,'manivelle':m,'biellette':b},['biellette'],['hanche','queue','manivelle'])),(f'manivelle {a}',({'hanche':r,'queue':r,'manivelle':m},['manivelle'],['hanche','queue']))]
for a in range(-150,151,15):J.append((f'bascule {a}',({'queue':rot(hip,[0,1,0],a)},['queue'],['corps','hanche','biellette','manivelle'])))
for a in range(-70,71,14):r=rot((0,0,0),[0,0,1],a);J.append((f'cou {a}',({'cou':r,'tete':r,'oreille d':r,'oreille g':r},['cou','tete'],['corps'])))
for a in range(-40,16,5):
    r=rot((0,0,258.5),[1,0,0],a);J.append((f'tete {a}',({'tete':r,'oreille d':r,'oreille g':r},['tete','oreille d','oreille g'],['cou','corps'])))
for a in range(-105,11,10):
    r=rot((0,-37,100),[1,0,0],a);J.append((f'pattes {a}',({'patte d':r,'patte g':r},['patte d','patte g'],['corps'])))
for a in range(-80,31,10):
    J.append((f'oreilles {a}',({'oreille d':rot((51.3,7,301.7),[.425,0,.905],a),'oreille g':rot((-51.3,7,301.7),[-.425,0,.905],-a)},['oreille d','oreille g'],['tete'])))
for a in range(0,360,30):J.append((f'roues {a}',({'roue d':rot((0,0,70),[1,0,0],a),'roue g':rot((0,0,70),[1,0,0],a)},['roue d','roue g'],['corps','patte d','patte g'])))
if __name__=='__main__':
    J=[j for j in J if j[0].split()[0] in('cou','tete','hanche')]
    t0=time.time();[get(n) for k in P_ for n in P_[k]]
    k,m=map(int,'0/1'.split('/'))
    with Pool(4) as P:R=P.map(cas,[j for _,j in J],chunksize=3)
    A_={}
    for (n,_),h in zip(J,R):
        for q,v in h.items():
            z=(n.split()[0],q);A_.setdefault(z,[]).append((float(n.split()[1]),v))
    for z,l in A_.items():print(*z,'n',len(l),'max',max(l,key=lambda t:t[1]),'min',min(l,key=lambda t:t[1]))
    mo={k:get('roue_d') for k in [0]}
    for s in SC:
        if s['id'].startswith('roue') and not s['kind']:print(s['id'],'distance moteur',round(man['#'+s['id']].min_gap(get('moteur_'+s['id'][5]),5),2))
    print(len(J),'poses',round(time.time()-t0),'s')
