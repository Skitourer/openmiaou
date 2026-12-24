import json
import numpy as np
from cands import C as CAND
MODE='body'
def zz(z): return z+(5 if z<45 else 10 if z<126 else 35 if z<176 else 42.5)
def sh(p):
    x,y,z=map(float,p)
    if MODE=='head':
        if z<104: return [x,y,z]
        return [x*(1.12 if z>176 else 1),y*(1.12 if z>176 else 1),zz(z)-10]
    k=1.12 if z>176 else 1.1
    return [x*k,y*k,zz(z)]
class N(list): 'coordonnée déjà à 35 cm'
def T(p): return list(map(float,p)) if isinstance(p,N) else sh(p)
WARN=[]
EXTRA=[]
def snap(p,d,size,kind,used):
    d=np.array(d,float);d/=np.linalg.norm(d)
    off=np.array([0,0,-10.]) if MODE=='head' else np.zeros(3)
    best=None
    for c in CAND+EXTRA:
        o=off if c not in EXTRA else 0*off
        if c[0] in used or c[3]!=size or (c[5]=='I')!=(kind=='insert') or c[2]@d<.97: continue
        q=c[1]+o;e=np.linalg.norm(q-np.array(p))
        if best is None or e<best[0]: best=(e,c,q)
    return best
USED=set()
class Film:
    def __init__(s,fps=24): s.steps=[];s.screws=[];s.fps=fps;s.placed=[];s.scr=[];s.cutnext=True;s.n=0;s.k=0
    def module(s,parts=(),scr=()): s.placed=list(parts);s.scr=list(scr);s.cutnext=True
    def step(s,title,tip,cam,pose=(0,0,0),new=True,**k):
        if new:s.n+=1
        st=dict(title=title,tip=tip,pose=list(pose),n=s.n,base=list(s.placed),scr0=list(s.scr),moves=[],act=[],marks=[],cut=s.cutnext,cam=[dict(t=0,tgt=T(cam[0]),az=cam[1],el=cam[2],dist=cam[3]*1.13)],**k)
        s.cutnext=False;s.steps.append(st);return Step(s,st)
    def save(s,p,tools):
        for st in s.steps: st['floor']=st.pop('_floor',None) or (st['base'] or [q for m in st['moves'] for q in m['parts']])
        json.dump(dict(fps=s.fps,count=s.n,steps=s.steps,screws=s.screws,tools=tools),open(p,'w'),ensure_ascii=False)
        print(len(s.steps),'plans',s.n,'étapes',len(s.screws),'vis',round(sum(x['dur'] for x in s.steps),1),'s')
class Step:
    def __init__(s,f,d): s.f=f;s.d=d;s.t=1.0 if not d['cut'] else .5
    def cam(s,tgt,az,el,dist,h=1.1,t=None):
        t=s.t if t is None else t; s.d['cam'].append(dict(t=max(t,.02),tgt=T(tgt),az=az,el=el,dist=dist*1.13,h=h));return s
    def move(s,parts,path,dur=1.5,screws=(),wait=.3,overlap=0):
        t0=s.t-overlap; P=[list(map(float,p)) for p in path]
        s.d['moves'].append(dict(parts=list(parts),path=P,t0=t0,t1=t0+dur,screws=list(screws)))
        s.f.placed+=[p for p in parts if p not in s.f.placed]
        if screws: s.d['scrMove']=s.d.get('scrMove',[])+list(screws); s.f.scr+=[i for i in screws if i not in s.f.scr]
        s.t=t0+dur+wait;return s
    def mark(s,p,label,dur=2.4,at=None,**k):
        t=s.t if at is None else at; s.d['marks'].append(dict(p=T(p),label=label,t0=t,t1=t+dur,**k));return s
    def ghost(s,parts,t0,t1): s.d.setdefault('ghosts',[]).append(dict(parts=list(parts),t0=t0,t1=t1));return s
    def morph(s,names,dur=1.6,wait=.3):
        s.d.setdefault('morph',[]).append(dict(names=list(names),t0=s.t,t1=s.t+dur));s.f.placed=[p for p in s.f.placed if not p.startswith('nappe_')]+[names[-1]];s.t+=dur+wait;return s
    def wait(s,t): s.t+=t;return s
    def floor(s,parts): s.d['_floor']=list(parts);return s
    def scr(s,pts,size,ln,tool,az,el,dist=205,kind='',label='',first=2.5,nxt=1.6,far=55,off=24,ids=None,ang=None,gap=.55,ghost=(),raw=0,reach=None):
        q_=[];used=set()
        for p,d in pts:
            if isinstance(p,N): q_.append((list(map(float,p)),d,ln));continue
            m0=sh(p); b=snap(m0,d,size,kind,used)
            if b is None: WARN.append(('RIEN',m0,size));q_.append((m0,d,ln));continue
            if MODE=='head' and m0[2]<108 and b[0]>3: q_.append((m0,d,ln));continue
            used.add(b[1][0]); USED.add(b[1][0])
            if b[0]>9: WARN.append((round(b[0],1),[round(v,1) for v in m0],b[1][0],s.f.steps[-1]['title']))
            q_.append((b[2].tolist(),b[1][2].tolist(),ln if kind=='insert' else b[1][4]))
        LN=[q[2] for q in q_];pts=[(q[0],q[1]) for q in q_]
        out=[];g0=s.t+.2
        for i,(p,d) in enumerate(pts):
            id=f's{s.f.k}';s.f.k+=1;L=first if i==0 else nxt
            m=sum(x*x for x in d)**.5; tg=[a+b/m*off for a,b in zip(p,d)]
            A=az[i] if isinstance(az,(list,tuple)) else az; E=el[i] if isinstance(el,(list,tuple)) else el
            t0=s.t+(gap if i==0 else .28)
            s.cam(N(tg),A,E,dist/1.05,h=1.0 if i==0 else .7,t=t0+.12)
            s.f.screws.append(dict(id=id,p=list(map(float,p)),d=list(map(float,d)),size=size,len=LN[i],kind=kind,label=label))
            a=dict(id=id,t0=t0,t1=t0+L,tool=tool,far=far)
            if ang is not None:a['ang']=ang[i] if isinstance(ang,(list,tuple)) else ang
            if reach is not None:a['reach']=reach
            s.d['act'].append(a);s.t=t0+L*.93;out.append(id)
        s.f.scr+=out;s.t+=.25
        if ghost:s.ghost(ghost,g0,s.t+.35)
        return out
    def end(s,extra=.7,mind=4.6): s.d['dur']=round(max(s.t+extra,mind),3);return s
TOOLS=dict(h25='Tournevis six pans 2,5 mm',h20='Tournevis six pans 2 mm',h15='Tournevis six pans 1,5 mm',ph='Petit cruciforme PH0',iron='Fer à souder',l25='Clé coudée 2,5 mm',l20='Clé coudée 2 mm',k25='Clé coudée 2,5 mm, grand côté')
