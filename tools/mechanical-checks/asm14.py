# simulation du montage : python3 asm14.py stl script [part/parts]
import sys;sys.path.insert(0,'build/a16')
from pos import *
import manifold3d as Mf,time,json
from multiprocessing import Pool
SRC=sys.argv[1]
ST=[];_c=[]
def fresh(t,base):
    global _c;_c=list(base);ST.append(('mod',t,None,list(_c)))
def cur():return _c
def put(n,path):
    n=n if isinstance(n,list) else [n];ST.append(('put',n,[np.array(p,float) for p in path],list(_c)));_c.extend(x for x in n if x not in _c)
R_={'M3':3.0,'M2,5':2.6,'M2':2.15};SC=[]
def V(nm,p,d,size,ln,r=None,L=110):
    d=np.array(d,float);d/=np.linalg.norm(d);SC.append(dict(id=nm,p=list(map(float,p)),d=d.tolist(),size=size,len=ln,kind=''))
    ST.append(('scr',nm,(np.array(p,float),d,r or R_[size],L),list(_c)))
def I(nm,p,d):
    d=np.array(d,float);d/=np.linalg.norm(d);SC.append(dict(id=nm,p=list(map(float,p)),d=d.tolist(),size='M3',len=5.7,kind='insert'));ST.append(('scr','INS '+nm,(np.array(p,float),d,4,110),list(_c)))
exec(open(sys.argv[2]).read())
json.dump(SC,open('build/a16/screws.json','w'),ensure_ascii=False)
man={}
def get(n):
    if n not in man:
        m=load(SRC,n);man[n]=Mf.Manifold(Mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
    return man[n]
def drv(p,d,r,L,gap=.4):
    c=Mf.Manifold.cylinder(L,r,r,24)
    if L>100:c=c+Mf.Manifold.cylinder(90,9,9,24).translate([0,0,L])   # manche
    x=np.array([1,0,0]) if abs(d[0])<.9 else np.array([0,1,0]);x=x-d*x.dot(d);x/=np.linalg.norm(x);t=np.c_[x,np.cross(d,x),d,np.array(p)+d*gap]
    return c.transform(t)
def do(i):
    k,n,a,inst=ST[i]
    if k=='mod':return i,'== '+n,0
    hits={}
    if k=='put':
        for s in n:
            m=get(s);pts=[]
            for u,v in zip(a[:-1],a[1:]):
                q=max(2,int(np.linalg.norm(v-u)/2.5));pts+=[u+(v-u)*j/q for j in range(q)]
            pts.append(a[-1])
            for o in inst:
                if o in n:continue
                mo=get(o);bo=mo.bounding_box()
                for p in pts:
                    mm=m.translate(list(map(float,p)));b=mm.bounding_box()
                    if any(b[j]>bo[j+3] or b[j+3]<bo[j] for j in range(3)):continue
                    v=(mm^mo).volume()
                    if v>1.5 and v>hits.get(s+'/'+o,(0,))[0]:hits[s+'/'+o]=(round(v,1),np.round(p,1).tolist())
        t='pose '+'+'.join(n)
    else:
        c=drv(*a);hits={o:round((c^get(o)).volume(),1) for o in inst};hits={o:v for o,v in hits.items() if v>1.5};t='vis '+n
    return i,('OK  ' if not hits else 'NON ')+t+' '+(str(hits) if hits else ''),bool(hits)
if __name__=='__main__':
    t0=time.time()
    with Pool(4) as P:r=sorted(P.imap_unordered(do,range(len(ST)),chunksize=6))
    for _,s,b in r:
        if b or s.startswith('==') or '-v' in sys.argv:print(s)
    print('étapes',len(r),'à voir',sum(x[2] for x in r),round(time.time()-t0,1),'s')
