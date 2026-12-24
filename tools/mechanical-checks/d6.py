import sys;sys.argv=['x','build/s16','build/a16/sb14.py'];sys.path.insert(0,'build/a16')
import asm14 as S,re
from doigts import *
from multiprocessing import Pool
M=all_('build/s16','cable|fil|bus_|faisceau|nappe')
X=[1,0,0];Y=[0,1,0];Z=[0,0,1];F_=[0,-1,0]
def at(name):
    for k,n,a,c in S.ST:
        if k=='put' and name in n:return [x for x in c if x in M]
    raise KeyError(name)
END=[x for x in S.CORPS if x in M]
HD=[x for x in S.HEAD if x in M]
def fr(x,z,y,w,h):return ((x,y,z),F_,[(Z,h/2),(X,w/2)])
def tp(x,y,z,w,d):return ((x,y,z),Z,[(Y,d/2),(X,w/2)])
L=[]
for nm,e in(('avec le cadre posé','cable_pattes'),('avant le Pi','cable_roue_g'),('Pi posé','cable_module')):
    L+=[('carte/Pi, '+nm,e,tp(-3.55,-1,84.5,5,22)),('carte/module, '+nm,e,tp(-17,-2.6,84.5,15.9,5))]
def run(a):
    nm,c,(p,d,dims)=a;inst=[x for x in at(c)]
    if nm=='charge':inst=[x for x in inst if x not in('porte_prises','usb_c','contact_dock','contact_dock_c','contact_dock_g')]
    import io,contextlib;b=io.StringIO()
    with contextlib.redirect_stdout(b):check(M,inst,[(nm,p,d,dims)])
    return b.getvalue().strip()
if __name__=='__main__':
    with Pool(4) as P:print('\n'.join(P.map(run,L,chunksize=1)))
