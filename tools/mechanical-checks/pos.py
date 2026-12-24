# pose des STL v14 (35 cm) : translation déduite des boîtes monde écrites par robocad
import trimesh,numpy as np,os,re,sys
B={}
for l in open('build/a16/bodies.txt'):
    m=re.match(r'"([^"]+)": about x (\S+?)\.\.(\S+), y (\S+?)\.\.(\S+), z (\S+?)\.\.(\S+) mm',l)
    if m:B[m[1]]=np.array([float(q) for q in m.groups()[1:]]).reshape(3,2).T
sys.path.insert(0,'build/a7')
import importlib.util as iu
s_=iu.spec_from_file_location('pos7','build/a7/pos.py');p7=iu.module_from_spec(s_);s_.loader.exec_module(p7)
MIR=p7.MIR+['retenue']
def load(src,n):
    f=f'{src}/{n}.stl';m=False
    if not os.path.exists(f) and n.endswith('_g'):f=f'{src}/{n[:-2]}_d.stl';m=True
    if not os.path.exists(f) and n=='contact_dock_g':f=f'{src}/contact_dock.stl';m=True
    k=os.path.basename(f)[:-4];t=trimesh.load(f)
    if k in p7.TR:
        R=p7.TR[k].copy();R[:3,3]=0;t.apply_transform(R)
    d=B[k]-t.bounds
    if abs(d[0]-d[1]).max()>.06:print('??',k,d.round(2).tolist())
    t.apply_translation(d.mean(0))
    if m:t.vertices=t.vertices*[-1,1,1];t.faces=t.faces[:,::-1]
    t.merge_vertices();return t
def all_(src,skip=None):
    N=[f[:-4] for f in sorted(os.listdir(src)) if f.endswith('.stl')]
    for n in list(N):
        g=n[:-2]+'_g'
        if n.endswith('_d') and g in B and g not in N:N.append(g)
        if n=='contact_dock' and 'contact_dock_g' in B:N.append('contact_dock_g')
    return {n:load(src,n) for n in N if not(skip and re.match(skip,n))}
