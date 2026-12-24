# écrit les pièces de visserie et les place dans main.asm.txt, à partir de screws.json (sb18.py)
import json,sys,re,numpy as np,unicodedata
D=sys.argv[1];SC=json.load(open('build/a16/screws.json'));A=np.array
N={'M3':3,'M2,5':2.5,'M2':2};C={'M3':1.25,'M2,5':1.0,'M2':.8}
HD={('M3','c'):(2.75,3,2.5),('M3','b'):(2.85,1.65,2),('M3','f'):(3,0,2),('M3','g'):(1.25,0,1.5),('M2,5','c'):(2.25,2.5,2),('M2,5','b'):(2.35,1.5,1.5),('M2,5','p'):(2.4,2,0),('M2','c'):(1.9,2,1.5),('M2','p'):(1.9,1.5,0)}
NM={'c':'tête cylindrique six pans creux','b':'tête bombée six pans creux','f':'tête fraisée six pans creux','g':'sans tête, six pans creux','p':'tête cruciforme'}
def fn(s,h):return f"vis_{s.lower().replace(',','')}_{dict(c='cylindrique',b='bombee',f='fraisee',g='sans_tete',p='cruciforme')[h]}"
used={}
for s in SC:
    if not s['kind']:used.setdefault((s['size'],s['head']),set()).add(s['len'])
for (sz,h),L in used.items():
    r,H,k=HD[sz,h];c=C[sz];L=sorted(L);nom=f"Vis {sz} x {{len}} {NM[h]}"
    if sz=='M2,5' and h=='p':nom='Vis à plastique 2,5 x {len}, tête cruciforme'
    if h in'cbp':pr=f"[[0, -len], [{c}, -len], [{c}, 0], [{r}, 0], [{r}, {H*.6 if h=='b' else H-.3:.2f}], [{r*.6 if h=='b' else r-.3:.2f}, {H}], [0, {H}]]";top=H
    elif h=='f':pr=f"[[0, -len], [{c}, -len], [{c}, -2], [{r}, -0.25], [0, -0.25]]";top=-.25
    else:pr=f"[[0, -len], [{c}, -len], [{c}, 0], [0, 0]]";top=0
    dp={'c':H*.55,'b':H*.6,'f':1.1,'g':1.5,'p':.9}[h]
    if k:
        R=k/2/np.cos(np.pi/6);cut='polygon(['+', '.join(f'[{R*np.cos(a*np.pi/3):.3f}, {R*np.sin(a*np.pi/3):.3f}]' for a in range(6))+'])'
    else:cut=f"rect({r*1.1:.2f}, 0.5) + rect(0.5, {r*1.1:.2f})"
    t=f'''partdown 2
part "{'Vis à plastique 2,5' if sz=='M2,5' and h=='p' else 'Vis '+sz}, {NM[h]}" {{
  material "Steel"
  color "#5d636d"
  bought
  designation "{nom}"
  param len: length = {L[0]} in 4..30 "Longueur"
  // Filetage dessiné lisse, au diamètre du fond de filet. L'origine est sous la tête
  sketch half on xz {{ s = polygon({pr}) }}
  screw = revolve(half, axis: y)
  sketch key_plan on xy({top}) {{ key = {cut} }}
  key = cut(key_plan, depth: {dp:.2f})
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}
'''
    open(f'{D}/{fn(sz,h)}.part.txt','w').write(t)
open(f'{D}/insert_m3.part.txt','w').write('''partdown 2
part "Insert laiton M3" {
  material "Brass"
  color "#d8a93a"
  bought
  designation "Insert à chaud M3, 5,7 mm de long"
  // Posé au fer dans un trou de 4 mm, au ras de la face
  sketch ring_plan on xy(-5.7) { ring = circle(d: 3.96) - circle(d: 2.6) }
  ring = extrude(ring_plan, 5.7)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
''')
open(f'{D}/ecrou_m3.part.txt','w').write('''partdown 2
part "Écrou M3" {
  material "Steel"
  color "#8a8f98"
  bought
  designation "Écrou M3 hexagonal, 5,5 mm sur plats"
  sketch nut_plan on xy(-1.2) { nut = polygon([[3.175, 0], [1.588, 2.75], [-1.588, 2.75], [-3.175, 0], [-1.588, -2.75], [1.588, -2.75]]) - circle(d: 2.6) }
  nut = extrude(nut_plan, 2.4)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
''')
def RF(o,z,x):
    z=A(z,float);z/=np.linalg.norm(z);x=A(x,float);x/=np.linalg.norm(x);return A(o,float),np.c_[x,np.cross(z,x),z]
I_=([0,0,1],[1,0,0]);H=42.5
CA={'corps':('bas.home',RF([0,0,0],*I_)),'hanche':('hanche.home',RF([0,8,10],*I_)),'queue':('moyeu_queue.roll',RF([0,58,80],[0,1,0],[1,0,0])),
'biellette':('biellette.a',RF([0,24.947,90.165],[1,0,0],[0,1,0])),'manivelle':('manivelle.axis',RF([0,16,76.9],[1,0,0],[0,1,0])),
'cou':('cou.home',RF([0,0,H],*I_)),'tete':('masque.home',RF([0,0,H],*I_)),
'patte d':('patte_d.shoulder',RF([0,-37,100],[1,0,0],[0,1,0])),'patte g':('patte_g.shoulder',RF([0,-37,100],[-1,0,0],[0,1,0])),
'oreille d':('oreille_d.seat',RF([51.3,7,259.2+H],[.425,0,.905],[.905,0,-.425])),'oreille g':('oreille_g.seat',RF([-51.3,7,259.2+H],[-.425,0,.905],[-.905,0,-.425])),
'roue d':('roue_d.hub',RF([72,0,70],[1,0,0],[0,1,0])),'roue g':('roue_g.hub',RF([-72,0,70],[-1,0,0],[0,-1,0]))}
def car(i):
    if i.startswith('biellette/man'):return'manivelle'
    if i.startswith('biellette'):return'biellette'
    if i.startswith('manivelle'):return'manivelle'
    if i.startswith('servo bascule'):return'hanche'
    if re.match('moyeu queue|queue|bout |patin',i):return'queue'
    if re.match('cou/|servo tête',i):return'cou'
    if re.match('étrier|servo oreille|carte tête|face|caméra|masque|crâne',i):return'tete'
    m=re.match('moyeu oreille ([dg])|(oreille|patte|roue) ([dg])',i)
    if m:return('oreille '+m[1]) if m[1] else m[2]+' '+m[3]
    if i.startswith('cabochon'):return'roue '+i[9]
    return'corps'
def slug(t):
    t=unicodedata.normalize('NFD',t).encode('ascii','ignore').decode().lower().replace('-','m');return re.sub('[^a-z0-9]+','_',t).strip('_')
f=lambda v:'['+', '.join(f'{round(float(x),4)+0:g}' for x in v)+']'
out=['\n  // Visserie : chaque vis, insert et écrou à sa place, avec sa vraie longueur'];seen={};rep=[]
E=[dict(id=f'écrou platine {n}',p=[58.3*s,-7,116.3],d=[s,0,0],kind='ecrou') for s,n in((1,'d'),(-1,'g'))]
for s in SC+E:
    k={'insert':'insert_','ecrou':''}.get(s['kind'],'vis_')+slug(s['id']);assert k not in seen,k;seen[k]=1
    c,(o,R)=CA[car(s['id'])];d=A(s['d']);p=A(s['p'])
    if car(s['id']).startswith('roue g'):p=p*[1,-1,1];d=d*[1,-1,1]
    x=A([0,1,0.]) if abs(d[1])<.9 else A([1,0,0.]);x=x-d*x.dot(d);x/=np.linalg.norm(x)
    if s['kind']=='ecrou':x=A([0,0,1.])
    pl={'insert':'insert_m3','ecrou':'ecrou_m3'}.get(s['kind']) or fn(s['size'],s['head'])
    L='' if s['kind'] else f", len: {s['len']}"
    out.append(f'  use {k} = part("{pl}.part"{L})\n  joint pose_{k} = fixed({c}, {k}.seat, same_way: true, offset_a: place(origin: {f(R.T@(p-o))}, z: {f(R.T@d)}, x: {f(R.T@x)}))')
    rep.append((k,p.tolist(),d.tolist(),pl,s.get('len')))
m=open(f'{D}/main.asm.txt').read();m=m.split('\n  // Visserie :')[0].rstrip();m=m[:-1].rstrip() if m.endswith('}') else m
open(f'{D}/main.asm.txt','w').write(m+'\n'+'\n'.join(out)+'\n}\n');json.dump(rep,open('build/a16/visplace.json','w'))
print(len(rep),'pièces de visserie')
