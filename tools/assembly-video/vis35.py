# têtes, longueurs et sièges réels des vis : film.json corrigé d'après la liste des vis du modèle 3D
import sys,json,numpy as np
f,l=sys.argv[1:3];F=json.load(open(f));S=[s for s in json.load(open(l)) if not s['kind']];n=0
N={'f':'tête fraisée','b':'tête bombée'}
for s in F['screws']:
    if s['kind'] in('insert','grub'):continue
    p=np.array(s['p'],float);d=np.array(s['d'],float);b=[(np.linalg.norm(np.array(t['p'])-p),t) for t in S if t['size']==s['size'] and np.dot(t['d'],d)>.97]
    e,t=min(b,key=lambda q:q[0]) if b else (99,None)
    if e>3:print('sans équivalent',s['size'],s['len'],np.round(p,1).tolist());continue
    n+=1
    if t['len']!=s['len']:print('longueur',t['id'],s['len'],'->',t['len'])
    s.update(p=t['p'],d=t['d'],len=t['len'],head=t['head'])
    if t['head'] in N:s['label']=f"{t['size']} x {t['len']} {N[t['head']]}"
T={('M3','f'):'h20',('M3','b'):'h20',('M2,5','b'):'h15'}   # clé réelle de chaque tête
I={s['id']:s for s in F['screws']}
for st in F['steps']:
    for a in st['act']:
        q=I[a['id']];k=T.get((q['size'],q.get('head')))
        if k and a['tool'][0]=='h':a['tool']=k
json.dump(F,open(f,'w'),ensure_ascii=False);print(n,'vis calées sur le modèle')
