from lib import *
import json,re
from ti_pads import PADS
b=Bd('charge',4); P=lambda x,y:(x+50,50-y)
F,Bt,I1,I2=pcbnew.F_Cu,pcbnew.B_Cu,pcbnew.In1_Cu,pcbnew.In2_Cu
b.outline([P(-14,-15.5),P(14,-15.5),P(14,15.5),P(-14,15.5)])
# BQ25798 : empreinte RQM0029A de la bibliothèque KiCad ; les 4 pastilles d'angle en L sont faites de deux rectangles
L={'1':(-1.9,-1.6,(-.3,-.1,.65,.1),(.45,-.6,.65,.1)),'9':(-1.4,1.85,(-.1,-.35,.1,.35),(-.8,-.35,.1,-.15)),'16':(1.85,1.6,(-.55,-.1,.35,.1),(-.55,-.1,-.35,.6)),'24':(1.8625,-1.6,(-.6125,-.1,.3375,.1),(-.6125,-.6,-.4125,.1))}
pads=[p for p in PADS if p[0] not in L]
for n,(x,y,*R) in L.items():
    for x0,y0,x1,y1 in R: pads.append((n,round(x+(x0+x1)/2,4),round(y+(y0+y1)/2,4),'s',round(x1-x0,4),round(y1-y0,4),0))
f=b.custom('Texas_RQM0029A',pads,(-2.3,-2.4,2.3,2.4)); IX,IY=4.6,-1.0
N={2:'VBUS',3:'VBUS',4:'BTST1',5:'REGN',6:'DPDM',7:'DPDM',8:'VDOCK',9:'VUSB',10:'ACDRV2',11:'ACDRV1',13:'CE',14:'SCL',15:'SDA',16:'TS',17:'ILIM',18:'BATP',19:'BTST2',20:'PROG',22:'VBAT',23:'VBAT',24:'SDRV',25:'SYS',26:'SW2',27:'GND',28:'SW1',29:'PMID'}
b.put('U1',f,'BQ25798RQMR',P(IX,IY),0,nets={str(k):v for k,v in N.items()})
b.put('L1','Inductor_SMD:L_Coilcraft_XAL4030-XXX','2,2 uH XAL4030-222',P(IX,5.15),0,nets={'1':'SW1','2':'SW2'})
j=b.put('J1',J+'PH_S6B-PH-SM4-TB_1x06-1MP_P2.00mm_Horizontal','JST PH 6 couchée (carte arrière)',P(-8.95,0),-90,nets={'1':'VUSB','2':'VDOCK','3':'GND','4':'GND','5':'TS','6':'VBAT','MP':'GND'})
C12='Capacitor_SMD:C_1206_3216Metric'; C4='Capacitor_SMD:C_0402_1005Metric'
for i,y in enumerate((2.65,5.05,7.45)):
    b.put('C%d'%(1+i),C12,'10u 25V',P(-1.2,y),180,nets={'1':'PMID','2':'GND'}); b.put('C%d'%(4+i),C12,'10u 25V',P(10.4,y),0,nets={'1':'SYS','2':'GND'})
for i,y in enumerate((4.0,6.4)): b.put('C%d'%(7+i),C12,'10u 25V',P(10.4,y),0,'B',nets={'1':'SYS','2':'GND'})
for i,y in enumerate((.25,-2.15)): b.put('C%d'%(9+i),C12,'10u 25V',P(11.1,y),0,nets={'1':'VBAT','2':'GND'})
b.put('C11','C8','10u 16V',P(-.85,.35),180,nets={'1':'VBUS','2':'GND'}); b.put('C12','C8','10u 16V',P(-.85,-1.75),180,nets={'1':'VBUS','2':'GND'})
b.put('C13',C4,'100n 50V',P(2.75,2.02),90,nets={'1':'PMID','2':'GND'}); b.put('C14',C4,'100n 50V',P(6.45,2.02),90,nets={'1':'SYS','2':'GND'})
b.put('C15',C4,'100n 50V',P(1.78,.3),0,'B',nets={'1':'VBUS','2':'GND'})
b.put('C16','C','4u7 10V',P(.7,-3.65),180,nets={'1':'REGN','2':'GND'})
b.put('C17',C4,'47n 50V',P(3.35,1.9),90,'B',nets={'1':'BTST1','2':'SW1'}); b.put('C18',C4,'47n 50V',P(5.85,1.9),90,'B',nets={'1':'BTST2','2':'SW2'})
b.put('C19',C4,'1n 50V',P(7.0,-1.0),-90,'B',nets={'1':'SDRV','2':'GND'})
# Entrées : le premier chargeur valide passe, l'autre reste isolé (transistors dos à dos)
for i,(n,y) in enumerate((('VUSB',13.4),('VDOCK',10.5))):
    k=2*i+1
    b.put('Q%d'%k,'S23','AO3400A',P(-2.8,y),180,nets={'1':'ACDRV%d'%(i+1),'2':'S%d'%(i+1),'3':n}); b.put('Q%d'%(k+1),'S23','AO3400A',P(1.4,y),0,nets={'1':'ACDRV%d'%(i+1),'2':'S%d'%(i+1),'3':'VBUS'})
    b.put('D%d'%(i+1),'Diode_SMD:D_SMF','SMF5.0A',P(-7.0,y),180,nets={'1':n,'2':'GND'})
    b.put('D%d'%(i+3),'DZ','BZT52C10',P(-.6,y),0,'B',nets={'1':'ACDRV%d'%(i+1),'2':'S%d'%(i+1)})
    b.put('C%d'%(20+i),'C','1u 25V',P(-7.6,y),0,'B',nets={'1':n,'2':'GND'})
S=[('R1','13k7','PROG','GND',11.0,-5.3),('R2','100k','REGN','ILIM',.6,-7.0),('R3','56k','ILIM','GND',4.0,-7.0),('R4','9k31','REGN','TS',.6,-8.8),('R5','432k','TS','GND',4.0,-8.8),('R6','100','VBAT','BATP',9.4,-7.6),
('R7','10k','REGN','SDA',.6,-10.6),('R8','10k','REGN','SCL',4.0,-10.6),('R9','10k','CE','GND',.6,-12.4)]
for r,v,n1,n2,x,y in S: b.put(r,'R',v,P(x,y),0,nets={'1':n1,'2':n2})
b.tp('TP1','VBUS',P(6.6,13.4)); b.tp('TP2','GND',P(5.6,10.2)); b.tp('TP3','REGN',P(4.0,-13.2)); b.tp('TP4','VBAT',P(7.4,-12.0)); b.tp('TP5','SYS',P(8.9,10.2))
for i,(x,y) in enumerate(((-11.5,13),(11.5,13),(-11.5,-13),(11.5,-13))):
    h=b.custom('Vis_M2.5',[],None,[(0,0,2.7)]); b.put('T%d'%(i+1),h,'M2,5',P(x,y))
    k=pcbnew.ZONE(b.b); k.SetIsRuleArea(True); k.SetDoNotAllowTracks(True); k.SetDoNotAllowVias(True); k.SetDoNotAllowCopperPour(True); k.SetDoNotAllowPads(False); k.SetDoNotAllowFootprints(False)
    ls=pcbnew.LSET(); [ls.AddLayer(q) for q in(F,Bt,I1,I2)]; k.SetLayerSet(ls); o=k.Outline(); o.NewOutline(); [o.Append(M(x+50+2.4*math.cos(a*math.pi/12)),M(50-y+2.4*math.sin(a*math.pi/12))) for a in range(24)]; b.b.Add(k)
ALL=[P(-13.7,-15.2),P(13.7,-15.2),P(13.7,15.2),P(-13.7,15.2)]
for l,q in((I1,True),(I2,False),(Bt,False),(F,False)): b.zone('GND',l,ALL,0,solid=q)
R=lambda x0,y0,x1,y1:[P(x0,y0),P(x1,y0),P(x1,y1),P(x0,y1)]
b.zone('PMID',F,[P(-.5,1.55),P(2.2,1.55),P(2.2,1.15),P(3.55,1.15),P(3.55,.2),P(3.85,.2),P(3.85,1.65),P(2.0,1.75),P(2.0,8.5),P(-.5,8.5)],3,clr=.15,minw=.2)
b.zone('SYS',F,[P(5.35,.2),P(5.65,.2),P(5.65,1.15),P(7.2,1.15),P(7.2,1.6),P(9.7,1.6),P(9.7,8.5),P(7.3,8.5),P(7.3,1.75),P(5.35,1.65)],3,clr=.15,minw=.2)
b.zone('SYS',Bt,R(7.6,2.9,9.7,7.6),3)
b.zone('VBAT',F,R(6.2,-1.0,9.7,-3.3)[:0] or [P(6.2,-.35),P(7.9,-.35),P(7.9,-3.3),P(10.4,-3.3),P(10.4,1.3),P(8.0,1.3),P(8.0,.35),P(6.2,.35)],3,clr=.15,minw=.2)
b.zone('VBUS',F,[P(-.6,1.25),P(1.4,1.25),P(1.4,.35),P(3.0,.35),P(3.0,-.35),P(1.4,-.35),P(1.4,-3.7),P(.8,-3.7),P(.8,-2.7),P(-.6,-2.7)],3,clr=.15,minw=.2)
b.zone('SW1',F,[P(4.05,.2),P(4.25,.2),P(4.25,2.4),P(4.0,3.2),P(4.0,6.8),P(2.85,6.8),P(2.85,3.2),P(4.0,2.4)],4,clr=.15,minw=.2)
b.zone('SW2',F,[P(5.15,.2),P(4.95,.2),P(4.95,2.4),P(5.2,3.2),P(5.2,6.8),P(6.35,6.8),P(6.35,3.2),P(5.2,2.4)],4,clr=.15,minw=.2)

def tr(n,l,w,*pts):
    for p,q in zip(pts,pts[1:]):
        t=pcbnew.PCB_TRACK(b.b); p,q=P(*p),P(*q); t.SetStart(V(M(p[0]),M(p[1]))); t.SetEnd(V(M(q[0]),M(q[1]))); t.SetWidth(M(w)); t.SetLayer(l); t.SetNet(b.net(n)); t.SetLocked(True); b.b.Add(t)
def via(n,x,y,d=.6,h=.3):
    v=pcbnew.PCB_VIA(b.b); p=P(x,y); v.SetPosition(V(M(p[0]),M(p[1]))); v.SetWidth(M(d)); v.SetDrill(M(h)); v.SetNet(b.net(n)); b.b.Add(v)
tr('VUSB',F,1.0,(-6.1,5),(-6.1,8.5)); [via('VUSB',x,8.5) for x in(-6.1,-5.3)]; tr('VUSB',F,.8,(-6.1,8.5),(-5.3,8.5)); tr('VUSB',Bt,1.0,(-5.7,8.5),(-5.7,11.6),(-4.6,12.3)); [via('VUSB',x,12.4) for x in(-5.0,-4.2)]; tr('VUSB',F,.7,(-5.0,12.4),(-4.2,12.4),(-4.2,13.6)); tr('VUSB',F,.7,(-5.3,13.6),(-3.8,13.6))
tr('VDOCK',F,.9,(-6.1,3),(-3.95,3)); [via('VDOCK',-3.95,y) for y in(3.4,2.6)]; tr('VDOCK',Bt,1.0,(-3.95,2.6),(-3.95,9.6)); [via('VDOCK',x,9.3) for x in(-4.3,-3.6)]; tr('VDOCK',F,.7,(-4.3,9.3),(-3.8,9.3),(-3.8,10.5),(-5.3,10.5))
b.zone('VBUS',F,R(1.7,10.1,4.2,14.1),2); b.zone('VBUS',Bt,[P(.6,-2.3),P(1.6,-2.3),P(1.6,8.6),P(4.3,9.6),P(4.3,14.2),P(2.4,14.2),P(2.4,9.6),P(.6,8.6)],3,clr=.2)
tr('VBUS',F,.8,(2.34,10.5),(3.6,10.5),(3.6,13.6),(2.34,13.6)); tr('VBUS',Bt,1.0,(3.6,13.6),(3.6,10.5),(1.1,8.5),(1.1,-1.8)); [via('VBUS',3.6,y) for y in(10.5,11.4,12.4,13.4)]; [via('VBUS',1.1,y,.5,.25) for y in(.05,-.6,-1.25,-1.9)]
tr('VBUS',F,.5,(1.1,.35),(1.1,-1.9)); tr('VBUS',F,.6,(1.1,.35),(.1,.35)); tr('VBUS',F,.5,(1.1,-1.8),(.1,-1.75)); tr('VBUS',F,.25,(1.1,-.2),(2.7,-.2),(2.7,.2),(1.1,.2));
[via('VBAT',8.3,y) for y in(-1.3,-2.1,-2.9)]; tr('VBAT',Bt,1.2,(8.3,-1.3),(8.3,-3.3),(6.5,-5.0),(-4.0,-5.0)); [via('VBAT',-3.9,y) for y in(-4.6,-5.4)]; tr('VBAT',F,.9,(-6.1,-5),(-3.9,-5)); tr('VBAT',F,.7,(8.3,-1.3),(8.3,-2.9)); tr('VBAT',F,.8,(8.4,-2.15),(9.6,-2.15),(9.6,.25)); tr('VBAT',F,.25,(6.5,-.2),(8.2,-.2),(8.3,-1.3)); tr('VBAT',F,.25,(6.5,.2),(9.6,.25))
tr('PMID',F,1.0,(.28,2.65),(.28,7.45)); tr('PMID',F,.2,(3.7,.95),(3.7,1.52),(2.9,1.52)); tr('PMID',F,.5,(2.9,1.52),(1.2,1.9),(.28,2.65))
tr('SYS',F,1.0,(8.92,2.65),(8.92,7.45)); tr('SYS',F,.2,(5.5,.95),(5.5,1.52),(6.3,1.52)); tr('SYS',F,.5,(6.3,1.52),(7.9,1.9),(8.92,2.65)); [via('SYS',7.8,y) for y in(3.6,4.5,5.4,6.3)]; tr('SYS',F,.8,(7.8,3.6),(7.8,6.3)); tr('SYS',F,.8,(7.8,5.05),(8.9,5.05)); tr('SYS',Bt,.8,(7.8,3.6),(7.8,6.3)); tr('SYS',Bt,.8,(7.8,4.0),(8.9,4.0)); tr('SYS',Bt,.8,(7.8,6.3),(8.9,6.4))
tr('SW1',F,.2,(4.15,.7),(4.15,2.2),(3.4,3.6)); tr('SW2',F,.2,(5.05,.7),(5.05,2.2),(5.8,3.6))
tr('GND',F,.2,(4.6,.7),(4.6,-1.0)); [via('GND',x,y,.45,.25) for x in(4.3,4.9) for y in(-.6,-1.3)]; via('SW1',3.6,2.95,.45,.25); via('SW2',5.65,2.95,.45,.25); tr('SW1',Bt,.25,(3.6,2.95),(3.35,2.38)); tr('SW2',Bt,.25,(5.65,2.95),(5.85,2.38)); tr('SW1',F,.3,(3.6,2.95),(3.4,3.6)); tr('SW2',F,.3,(5.65,2.95),(5.8,3.6)); tr('SDRV',F,.2,(6.45,.6),(7.2,.72)); via('SDRV',7.2,.74,.45,.25)
tr('BTST1',F,.2,(2.7,-.6),(3.35,-.6)); via('BTST1',3.35,-.6,.45,.25); tr('BTST1',Bt,.2,(3.35,-.6),(3.35,1.42))
via('GND',2.3,2.8,.45,.25); tr('GND',F,.25,(2.75,2.5),(2.3,2.8)); via('GND',6.95,2.8,.45,.25); tr('GND',F,.25,(6.45,2.5),(6.95,2.8))
tr('VDOCK',F,.2,(2.7,-2.2),(2.15,-2.2),(1.75,-2.6)); via('VDOCK',1.75,-2.6,.45,.25); tr('VDOCK',I2,.2,(1.75,-2.6),(.3,-2.6),(-2.2,1.55),(-3.95,2.6))
tr('REGN',F,.2,(2.7,-1),(1.98,-1)); via('REGN',1.98,-1,.45,.25); tr('REGN',Bt,.3,(1.98,-1),(2.32,-1.34),(2.32,-3.5)); via('REGN',2.32,-3.5,.45,.25); tr('REGN',F,.4,(2.32,-3.5),(1.475,-3.65))
via('GND',-1.0,-3.65,.45,.25); tr('GND',F,.3,(-.075,-3.65),(-1.0,-3.65))
if __name__=='__main__':
    for r in('J1','Q1','Q2','D1'):
        print(r,[(p.GetNumber(),p.GetNetname(),round(p.GetPosition().x/1e6-50,2),round(50-p.GetPosition().y/1e6,2)) for p in b.b.FindFootprintByReference(r).Pads()])
    print('chev',b.overlaps())
    pcbnew.SaveBoard('charge0.kicad_pcb',b.b); json.dump([dict(ref=p['ref'],val=p['val'],nets=p['nets'],fp=str(p['f'].GetFPIDAsString()),side=p['side']) for p in b.parts],open('charge.json','w'))
