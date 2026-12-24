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
L=[('XT30 carte','cable_batterie',fr(-35,81.2,-47,11.2,5.8)),('queue','cable_queue',fr(-21.5,81.3,-43.6,8.6,5.4)),('cou','cable_cou',fr(-9,81.3,-43.6,8.6,5.4)),('pattes','cable_pattes',fr(3.5,81.3,-43.6,8.6,5.4)),('capteur','fils_capteur',fr(18.5,80.5,-41.6,14.9,5)),
('roue g','cable_roue_g',fr(-36.5,60,-40.6,7.3,3.5)),('roue d','cable_roue_d',fr(36.5,60,-40.6,7.3,3.5)),('sonde','cable_sonde',fr(23.5,60,-40.6,4.4,3.5)),('boutons','fils_boutons',fr(-24,60,-41.6,12.9,5)),('charge','cable_charge',fr(-9,60,-41.6,10.4,5)),('collier','fils_collier',fr(13.5,60,-41.6,8.6,5)),('fil dos','fil_dos',fr(3,60,-41.6,6.9,5)),
('pi/réglette','cable_pi',tp(-6.6,-19,139.8,12,5)),('carte/Pi','cable_pi',tp(-3.55,-1,92,5,22)),('carte/module','cable_module',tp(-17,-2.6,92,15.9,5)),('tete/réglette','cable_tete',tp(12.6,-19,139.8,12,5)),('ventilo/réglette','fil_ventilo',tp(30,2.4,139.8,6.9,5)),('cou haut','fils_cou',tp(-24,0,171,6,14)),
('module','cable_module',((-58.2,-17.8,137.6),[0,-1,0],[(X,2.2),(Z,6.9)]))]
def run(a):
    nm,c,(p,d,dims)=a;inst=at(c)
    if nm=='charge':inst=[x for x in inst if x not in('porte_prises','usb_c','contact_dock','contact_dock_c','contact_dock_g')]
    import io,contextlib;b=io.StringIO()
    with contextlib.redirect_stdout(b):check(M,inst,[(nm,p,d,dims)])
    return b.getvalue().strip()
if __name__=='__main__':
    with Pool(4) as P:print('\n'.join(P.map(run,L,chunksize=1)))
