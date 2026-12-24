from lib import *
COUPE=1
import json
from h1 import h1nets
b=Bd('avant'); P=lambda x,z:(x+50,120-z)
F,Bt,I1,I2=pcbnew.F_Cu,pcbnew.B_Cu,pcbnew.In1_Cu,pcbnew.In2_Cu
b.outline([P(-41,43),P(41,43),P(41,74),P(-41,74)])
h=b.put('H1','Connector_PinHeader_2.54mm:PinHeader_2x18_P2.54mm_Vertical','vers carte arrière',P(0,61),90,'F'); b.centre(h,P(0,61.46)); b.parts[-1]['nets']=h1nets(b,h,120-62.73)
def zh(ref,n,val,xy,nets):
    w=1.5*(n-1)/2
    f=b.custom('JST_ZH_B%dB-ZR'%n,[(i+1,-w+1.5*i,0,'t',.95,1.4,.7) for i in range(n)],(-w-1.5,-1.3-.2,w+1.5,2.2+.2)); return b.put(ref,f,val,xy,0,nets=nets)
def pl(ref,fp,val,xy,nets,rot=0):
    f=b.put(ref,fp,val,xy,rot,nets=nets); b.centre(f,xy) if 'SH_' not in fp else None; return f
SP='Connector_Molex:Molex_SPOX_5267-03A_1x03_P2.50mm_Vertical'
pl('J1','Connector_AMASS:AMASS_XT30UPB-M_1x02_P5.0mm_Vertical','XT30 (batterie)',P(-35,70.4),{'1':'GND','2':'VBAT'},0)
for r,v,x,n in(('J2','queue',-21.5,'V_QUEUE'),('J3','cou',-9.0,'V_COU'),('J4','pattes',3.5,'V_PATTES')): pl(r,SP,'5267-03A ('+v+')',P(x,70.5),{'1':'GND','2':n,'3':'BUS'})
pl('J5',ph(6),'JST PH 6 (capteur de distance)',P(18.5,70.5),{'1':'3V3','2':'GND','3':'SDA','4':'SCL','6':'TOF_LP'})
zh('J6',4,'JST ZH 4 (moteur gauche)',P(-36.5,50),{'1':'M1_RX5','2':'M1_TX5','3':'GND','4':'V_M1'})
zh('J7',4,'JST ZH 4 (moteur droit)',P(36.5,50),{'1':'M2_RX5','2':'M2_TX5','3':'GND','4':'V_M2'})
pl('J12',ph(5),'JST PH 5 (interrupteur, bouton)',P(-24,50),{'1':'SW','2':'GND','3':'BTN','4':'GND'})
pl('J9',ph(4),'JST PH 4 (charge 5 V)',P(-9,50),{'1':'VUSB','2':'VDOCK','3':'GND','4':'GND'})
pl('J10',ph(2),'JST PH 2 (caresse du dos)',P(3,50),{'1':'TOUCH','2':'GND'})
pl('J11',ph(3),'JST PH 3 (collier)',P(13.5,50),{'1':'5V_COL','2':'LED','3':'GND'})
zh('J8',2,'JST ZH 2 (sonde batterie)',P(23.5,50),{'1':'NTC','2':'GND'})
PT='MF-MSMF200/16X-2 (2 A)'; C=pcbnew
b.put('F1','F',PT,P(-21.5,65.85),180,nets={'1':'V_MOT','2':'V_QUEUE'})
for r,x,n in(('F2',-9.0,'V_COU'),('F3',3.5,'V_PATTES')): b.put(r,'F',PT,P(x,65.85),0,nets={'1':'V_MOT','2':n})
b.put('F4','F',PT,P(-37,54.0),180,nets={'1':'V_RM','2':'V_M1'})
b.put('F5','F',PT,P(37,56.5),0,nets={'1':'V_RM','2':'V_M2'})
b.put('F6','F','MF-MSMF050-2 (0,5 A)',P(17,65.9),0,nets={'1':'5V','2':'5V_COL'})
# Chaîne de puissance de gauche à droite : batterie, interrupteur, moteurs et servos, roues
def fet(r,x,rot,s_,g,d): b.put(r,'DFN','AON6407',P(x,55.9),rot,nets={'1':s_,'2':s_,'3':s_,'4':g,'5':d})
fet('Q1',-26.6,180,'VCOM','G1','VBAT'); fet('Q2',-19.7,0,'VCOM','G1','V_SW'); fet('Q3',-12.8,0,'V_SW','G3','V_MOT'); fet('Q7',-5.9,180,'VC','G7','V_MOT'); fet('Q10',1.0,0,'VC','G7','V_RM')
b.put('C1','CP','100u 25V',P(36.6,69.2),90,nets={'1':'V_MOT','2':'GND'})
b.put('D1','SMB','SMBJ13A',P(26.5,63.2),0,nets={'1':'V_MOT','2':'GND'})
b.put('D6','SMB','SMBJ15A',P(11,56),0,nets={'1':'V_RM','2':'GND'})
S=[('R1','R','100k',-21.4,46.9,'VCOM','G1'),('D2','DZ','BZT52C12',-17.6,46.6,'VCOM','G1'),('C2','C','100n',-21.4,45.4,'VCOM','G1'),('R2','R','22k',-23.9,43.8,'G1','SW'),
 ('R3','R','100k',-13.2,46.9,'V_SW','G3'),('D3','DZ','BZT52C12',-12.8,44.6,'V_SW','G3'),('C3','C8','220n 50V',-9.4,47.2,'V_SW','G3'),('C10','C8','22n 50V',-8.6,45.0,'G3','V_MOT'),('R4','R','47k',-5.4,46.9,'G3','G3D'),('R5','R','4k7',-5.4,43.95,'MOVE','GND'),
 ('R21','R','100k',2.2,46.9,'VC','G7'),('D5','DZ','BZT52C12',2.4,44.6,'VC','G7'),('C7','C8','220n 50V',6.2,47.2,'VC','G7'),('C11','C8','22n 50V',6.8,45.0,'G7','V_RM'),('R22','R','47k',10.0,46.9,'G7','G7D'),
 ('R23','R','1k',17.4,46.9,'ROUES','ROUES_G'),('R24','R','4k7',17.4,45.3,'ROUES_G','GND'),('R25','R','10k',20.8,46.9,'VBUS_S','VB_G'),('R26','R','100k',20.8,45.3,'VB_G','GND')]
for r,k,v,x,z,n1,n2 in S: b.put(r,k,v,P(x,z),0,'B',nets={'1':n1,'2':n2})
b.put('Q4','S23','BSS138',P(-2.0,45.6),0,'B',nets={'1':'MOVE','2':'GND','3':'G3D'})
b.put('Q8','S23','BSS138',P(13.7,45.6),0,'B',nets={'1':'ROUES_G','2':'GND','3':'G7D'})
b.put('Q9','S23','BSS138',P(20.5,55.0),0,'B',nets={'1':'VB_G','2':'GND','3':'ROUES_G'})
b.put('D7','S23','BAT54C',P(-2.2,51.0),0,'B',nets={'1':'VUSB','2':'VDOCK','3':'VBUS_S'})
# Signaux des roues : 5 V à l'aller, 1 kOhm au retour
for u,c,r,x,m in(('U5','C8','R27',-36.6,'M1'),('U6','C9','R28',36.6,'M2')):
    b.put(u,'S25','74AHCT1G125',P(x,45.6),0,'B',nets={'1':'GND','2':m+'_TX','3':'GND','4':m+'_TXA','5':'5V'})
    q=1 if x<0 else -1
    b.put('R29' if m=='M1' else 'R30','R','1k',P(-36.3 if m=='M1' else 36.9,48.2),180,'B',nets={'1':m+'_TXA' if 1 else '','2':m+'_TX5'})
    b.put(c,'C','100n',P(x+q*3.3,45.0),90,'B',nets={'1':'5V','2':'GND'}); b.put(r,'R','1k',P(x-q*2.9,45.6),90,'B',nets={'1':m+'_RX','2':m+'_RX5'})
b.tp('TP1','GND',P(24,56.6)); b.tp('TP2','V_RM',P(28.5,56.6)); b.tp('TP3','ROUES',P(20,56.6))
for i,(x,z) in enumerate(((29.4,69),(-29.4,63.5))):
    f=b.custom('Vis_M2.5',[],None,[(0,0,2.9)]); b.put('T%d'%(i+1),f,'M2,5',P(x,z)); 
    k=pcbnew.ZONE(b.b); k.SetIsRuleArea(True); k.SetDoNotAllowTracks(True); k.SetDoNotAllowVias(True); k.SetDoNotAllowCopperPour(True); k.SetDoNotAllowPads(False); k.SetDoNotAllowFootprints(False)
    ls=pcbnew.LSET(); [ls.AddLayer(q) for q in(F,Bt,I1,I2)]; k.SetLayerSet(ls); o=k.Outline(); o.NewOutline(); [o.Append(M(x+50+2.8*math.cos(a*math.pi/12)),M(120-z+2.8*math.sin(a*math.pi/12))) for a in range(24)]; b.b.Add(k)
ALL=[P(-40.7,43.3),P(40.7,43.3),P(40.7,73.7),P(-40.7,73.7)]
for l,s in((I1,True),(Bt,False),(F,False),(I2,False)): b.zone('GND',l,ALL,0,solid=s)
VBp=[P(-35.6,73),P(-31.2,73),P(-31.2,66.6),P(-32.6,65.2),P(-32.6,61.5),P(-31,60.2),P(-27.5,60),P(-23.9,59.9),P(-23.9,53.2),P(-30.4,53.2),P(-30.4,56.4),P(-40.5,56.4),P(-40.5,66.5),P(-35.6,66.5)]
VSp=[P(-21.2,53.2),P(-16.2,53.2),P(-16.2,54.75),P(-15.1,54.75),P(-15.1,58.7),P(-13.0,58.9),P(-13.0,61.2),P(-17.6,61.2),P(-17.6,58.8),P(-21.2,58.8)]
VMc=[P(-14.0,53.2),P(-3.7,53.2),P(-3.7,58.9),P(-5.1,58.9),P(-5.1,63.9),P(-12.6,63.9),P(-12.6,58.6),P(-14.0,58.6)]
VRc=[P(-.8,53.2),P(8.6,53.2),P(8.6,58.6),P(-.8,58.6)]
for q in(F,Bt): b.zone('VBAT',q,VBp,2); b.zone('V_SW',q,VSp,3); b.zone('V_MOT',q,VMc,3); b.zone('V_RM',q,VRc,2)
b.zone('V_MOT',I2,[P(-12.6,61.6),P(-5.1,61.6),P(-5.1,63.9),P(40.6,63.9),P(40.6,67.9),P(-26,67.9),P(-26,63.9),P(-12.6,63.9)],3)
b.zone('V_MOT',F,[P(34.6,63.8),P(38.6,63.8),P(38.6,67.5),P(34.6,67.5)],3)
def gap(n,x,l,xl,xr): b.zone(n,l,[P(xl,53.2),P(x,53.2),P(x,54.8),P(xr,54.8),P(xr,58.5),P(x,58.5),P(x,57.1),P(xl,57.1)],4)
for q in(F,Bt): gap('VCOM',-23.15,q,-24.6 if q==F else -23.7,-21.6 if q==F else -22.0); gap('VC',-2.45,q,-3.8 if q==F else -3.5,-1.2)
b.zone('V_RM',F,[P(-36,52.4),P(-32.4,52.4),P(-32.4,55.8),P(-36,55.8)],3)
b.zone('V_RM',F,[P(36,55.2),P(32.6,55.2),P(32.6,57.8),P(36,57.8)],3)
b.zone('V_MOT',F,[P(-20.3,64.0),P(-17.4,64.0),P(-17.4,67.6),P(-20.3,67.6)],3)
b.zone('V_MOT',F,[P(23.0,62),P(26.0,62),P(26.0,66.2),P(23.0,66.2)],3)
for x in(-9.0,3.5): b.zone('V_MOT',F,[P(x-3.9,64.3),P(x-1.4,64.3),P(x-1.4,66.9),P(x-3.9,66.9)],3)
b.zone('V_QUEUE',F,[P(-22.4,71.6),P(-20.6,71.6),P(-20.6,69.4),P(-22.2,67.4),P(-22.2,64.2),P(-24.6,64.2),P(-24.6,67.4),P(-22.4,69.4)],3)
for x,n in((-9.0,'V_COU'),(3.5,'V_PATTES')): b.zone(n,F,[P(x-.9,69.4),P(x-.9,71.6),P(x+.9,71.6),P(x+.9,69.4),P(x+3.1,67.1),P(x+3.1,64.2),P(x+1.5,64.2),P(x+1.5,66.9)],3)
VIA=[]
for n,x0 in(('VBAT',-26.6-.465),('V_SW',-19.7+.465),('V_MOT',-12.8+.465),('V_MOT',-5.9-.465),('V_RM',1.465)): VIA+=[(n,x0+dx,55.9+dz) for dx in(-.98,0,.98) for dz in(-1.1,0,1.1)]
VIA+=[('VBAT',x,z) for x in(-39.6,-38.3) for z in(58,59.5,61)]
VIA+=[('V_MOT',-17.9,z) for z in(64.5,65.7,66.9)]
for x in(-9.0,3.5): VIA+=[('V_MOT',x-3.5,64.9),('V_MOT',x-3.5,66.1)]
VIA+=[('V_RM',x,z) for x in(-33.7,-32.8) for z in(53.0,54.1,55.2)]
VIA+=[('VCOM',-22.55,z) for z in(55.5,56.6)]+[('VC',-2.45,z) for z in(55.4,56.5)]+[('V_MOT',x,65.5) for x in(23.6,24.6,25.6)]+[('V_MOT',x,64.6) for x in(35.6,36.6,37.6)]+[('G1',-23.85,59.0),('G1',-22.45,52.95),('G3',-15.55,52.95),('G7',-3.15,58.75),('G7',-1.75,52.95)]+[('V_RM',x,z) for x in(3.6,4.8) for z in(54.1,55.3)]
for n,x,z in VIA:
    v=pcbnew.PCB_VIA(b.b); v.SetPosition(V(M(x+50),M(120-z))); w=.6 if n[0]=='G' or abs(z-55.9)<2 and -30<x<5 else .7; tab=abs(z-55.9)<1.2 and min(abs(abs(x-c)-d) for c in(-27.065,-19.235,-12.335,-6.365,1.465) for d in(0,.98))<.01; v.SetWidth(M(.5 if tab else w)); v.SetDrill(M(.25 if tab else .3)); v.SetNet(b.net(n)); b.b.Add(v)
def tie(n,a,c,w=.25):
    t=pcbnew.PCB_TRACK(b.b); t.SetStart(V(M(a[0]),M(a[1]))); t.SetEnd(V(M(c[0]),M(c[1]))); t.SetWidth(M(w)); t.SetLayer(F); t.SetNet(b.net(n)); b.b.Add(t)
    v=pcbnew.PCB_VIA(b.b); v.SetPosition(V(M(c[0]),M(c[1]))); v.SetWidth(M(.6)); v.SetDrill(M(.3)); v.SetNet(b.net(n)); b.b.Add(v)
def tr(n,l,w,*pts):
    for p,q in zip(pts,pts[1:]):
        t=pcbnew.PCB_TRACK(b.b); p,q=P(*p),P(*q); t.SetStart(V(M(p[0]),M(p[1]))); t.SetEnd(V(M(q[0]),M(q[1]))); t.SetWidth(M(w)); t.SetLayer(l); t.SetNet(b.net(n)); t.SetLocked(True); b.b.Add(t)
for n,x,a,c in(('G1',-23.85,57.8,59.0),('G1',-22.45,54.0,52.95),('G3',-15.55,54.0,52.95),('G7',-3.15,57.8,58.75),('G7',-1.75,54.0,52.95)): tr(n,F,.25,(x,a),(x,c))
for n,x in(('VCOM',-22.55),('VC',-2.45)):
    a=-23.85 if n=='VCOM' else -3.15; c=a+1.4
    tr(n,F,.25,(a,54.0),(a,56.55),(x,56.6)); tr(n,F,.25,(c,57.8),(c,55.25),(x,55.5)); tr(n,Bt,.25,(x,56.6),(x,55.5),(a+.45,54.6),(a+.45,52.85)); 
tr('V_SW',F,.25,(-17.735,55.3),(-15.55,55.3),(-15.55,57.8)); tr('V_SW',Bt,.25,(-18.255,54.8),(-18.255,52.8)); tr('V_SW',F,.25,(-16.5,55.3),(-16.51,60.19),(-13.97,60.19))
tr('V_MOT',Bt,.25,(-11.355,54.8),(-7.345,54.8)); tr('V_MOT',Bt,.25,(-8.89,54.8),(-8.89,60.19)); tr('V_MOT',Bt,.25,(-11.355,54.8),(-11.355,52.8)); tr('V_MOT',Bt,.25,(-11.43,60.19),(-6.35,60.19)); tr('V_MOT',Bt,.25,(-11.43,62.73),(-6.35,62.73)); tr('V_MOT',Bt,.25,(-8.89,60.19),(-8.89,62.73))
tr('V_MOT',I2,1.5,(-8.89,62.73),(-8.89,65.5)); tr('V_MOT',I2,1.5,(-17.9,65.3),(5,65.3)); tr('V_MOT',I2,1.2,(5,65.3),(36.6,65.3)); tr('V_MOT',F,1.0,(36.6,64.6),(36.6,66.5)); tr('V_MOT',F,.5,(24.6,65.5),(24.3,63.2)); tr('V_MOT',F,.5,(-17.9,65.7),(-19.4,65.7))
for x in(-9.0,3.5): tr('V_MOT',F,.5,(x-3.5,66.1),(x-2.1,66.1))
tr('VBAT',Bt,.7,(-26.085,57.0),(-26.085,60.6)); tr('VBAT',Bt,.7,(-26.085,57.0),(-38.3,58.0)); tr('VBAT',F,1.5,(-38.3,59.5),(-35,65),(-32.5,70.4))
tr('V_RM',Bt,.25,(2.445,54.8),(2.445,52.8)); tr('V_RM',I2,1.3,(3.6,54.1),(1.3,51.8),(-32.8,51.8),(-32.8,54.1)); tr('V_RM',F,1.0,(-32.8,54.1),(-34.7,54.1))
tr('V_RM',F,1.8,(3.6,54.1),(5.0,52.7),(31.0,52.7),(34.0,55.7),(34.7,56.5)); tr('V_RM',F,1.5,(8.85,56),(8.85,52.7)); tr('V_RM',F,1.0,(28.5,56.6),(28.5,52.7))
tr('VCOM',Bt,.25,(-23.4,52.85),(-23.0,52.4),(-23.0,47.7),(-22.2,46.9))
def via(n,x,z):
    v=pcbnew.PCB_VIA(b.b); v.SetPosition(V(M(x+50),M(120-z))); v.SetWidth(M(.6)); v.SetDrill(M(.3)); v.SetNet(b.net(n)); b.b.Add(v)
tr('VUSB',Bt,.6,(-12,50),(-12.9,51.2),(-12.9,52.97)); via('VUSB',-12.9,52.97); tr('VUSB',I2,.5,(-12.9,52.97),(-9.3,52.97),(-9.3,58.6),(-10.16,59.3),(-10.16,61.0),(-9.7,61.46),(-5.08,61.46),(-3.81,62.73))
tr('VDOCK',Bt,.6,(-4.3,51.95),(-4.3,52.97)); via('VDOCK',-4.3,52.97); tr('VDOCK',I2,.5,(-4.3,52.97),(-3.95,53.5),(-3.95,58.9),(-3.81,60.19))
tr('GND',Bt,.25,(-4.58,43.95),(-3.9,43.62)); via('GND',-3.9,43.62); [t.SetWidth(M(.5)) or t.SetDrill(M(.25)) for t in b.b.GetTracks() if t.GetClass()=='PCB_VIA' and abs(t.GetPosition().y-M(76.38))<10 ]
tr('VDOCK',F,.6,(-10,50),(-9.2,51.9),(-4.3,51.9),(-4.3,52.97))
print('chev',b.overlaps())
pcbnew.SaveBoard('avant0.kicad_pcb',b.b); json.dump([dict(ref=p['ref'],val=p['val'],nets=p['nets'],fp=str(p['f'].GetFPIDAsString()),side=p['side']) for p in b.parts],open('avant.json','w'))
