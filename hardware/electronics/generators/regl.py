from lib import *
import json
b=Bd('reglette',4); P=lambda x,y:(x+50,50-y); F,Bt=pcbnew.F_Cu,pcbnew.B_Cu
b.outline([P(-19.5,-23.4),P(41,-23.4),P(41,-4),P(39.9,-4),P(39.9,-0.8),P(41,-0.8),P(41,5),P(37,5),P(37,8.8),P(24,8.8),P(24,5),P(22.3,5),P(22.3,-0.8),P(23.4,-0.8),P(23.4,-4),P(22.3,-4),P(22.3,-14.4),P(-19.5,-14.4)])
PI={2:'5V',4:'5V',8:'PI_TX',10:'PI_RX',7:'HEAD_RX',29:'HEAD_TX',12:'BCLK',35:'LRC',40:'DIN',37:'PI_OFF',1:'3V3',3:'SDA_X',5:'SCL_X',11:'FAN_PWM',**{k:'GND' for k in(6,9,14,20,25,30,34,39)}}
f=b.put('J3','Connector_PinSocket_2.54mm:PinSocket_2x20_P2.54mm_Vertical_SMD','embase 2x20 CMS (dessous)',P(10,-19),90,'B'); b.centre(f,P(10,-19)); nn={}
for p in f.Pads():
    q=p.GetPosition(); x,y=q.x/1e6-50,50-q.y/1e6; col=round((34.13-x)/2.54); assert abs(34.13-2.54*col-x)<.02,(x,y); pin=2*col+(1 if y>-19 else 2)
    if pin in PI: p.SetNet(b.net(PI[pin])); nn[p.GetNumber()]=PI[pin]
b.parts[-1]['nets']=nn
SM=J+'PH_B%dB-PH-SM4-TB_1x%02d-1MP_P2.00mm_Vertical'
g=b.put('J1',SM%(10,10),'JST PH 10 (carte maison)',P(-6.6,-19),0,nets={**{str(i+1):n for i,n in enumerate(['GND','PI_OFF','PI_TX','PI_RX','GND','GND','GND','5V','5V','5V'])}})
h=b.put('J2',SM%(4,4),'JST PH 4 (tête)',P(12.6,-19),0,nets={'1':'5V_T','2':'GND','3':'HEAD_TX','4':'HEAD_RX'})
for q in(g,h): bb=q.GetBoundingBox(False,False); print([round(v/1e6-50,2) for v in(bb.GetX(),bb.GetRight())],[round(50-v/1e6,2) for v in(bb.GetY(),bb.GetBottom())],[round(p.GetPosition().x/1e6-50,1) for p in q.Pads()])
f=b.custom('Fils_ampli',[(i+1,-5.08+2.54*i,0,'t',1.7,1.7,1.0) for i in range(5)],(-6.6,-1.3,6.6,1.3),[])
b.put('J4',f,'5 fils (ampli DFR0954)',P(28.56,-13.2),0,nets={'1':'5V','2':'GND','3':'BCLK','4':'LRC','5':'DIN'})
b.put('C1','C8','22u 10V',P(27,-10),0,nets={'1':'5V','2':'GND'}); b.put('C2','C8','22u 10V',P(31.2,-10),0,nets={'1':'5V','2':'GND'})
b.put('J5',J+'PH_B2B-PH-SM4-TB_1x02-1MP_P2.00mm_Vertical','JST PH 2 (ventilateur 5 V)',P(30.5,3.6),0,nets={'1':'5V_V','2':'FAN_N','MP':'GND'})
b.put('Q1','S23','AO3400A',P(27,-6.6),0,nets={'1':'FAN_PWM','2':'GND','3':'FAN_N'})
b.put('R1','R','10k',P(31.3,-7.6),0,nets={'1':'3V3','2':'FAN_PWM'})
b.put('D1','DZ','1N4148W',P(36.6,-6.6),0,nets={'1':'5V_V','2':'FAN_N'})
b.put('F1','F','MF-MSMF200/16X-2 (2 A)',P(22.5,-18.9),90,nets={'1':'5V_T','2':'5V'})
b.put('F2','F','MF-MSMF050-2 (0,5 A)',P(27.2,-18.9),90,nets={'1':'5V_V','2':'5V'})
b.put('J6',J+'SH_BM04B-SRSS-TB_1x04-1MP_P1.00mm_Vertical','JST SH 4 (extension V2, brochage Qwiic)',P(38,-12),90,nets={'1':'GND','2':'3V3_X','3':'SDA_X','4':'SCL_X','MP':'GND'})
b.put('F3','Fuse:Fuse_0805_2012Metric','MF-PSMF020X-2 (0,2 A)',P(34.1,-10),90,nets={'1':'3V3','2':'3V3_X'})
b.tp('TP1','GND',P(38.6,2.6)); b.tp('TP2','5V',P(39.3,-19.6)); b.tp('TP3','FAN_N',P(24.3,-10))
def tr(n,pts,w,l=F):
    for p,q in zip(pts,pts[1:]):
        t=pcbnew.PCB_TRACK(b.b); t.SetStart(V(M(p[0]),M(p[1]))); t.SetEnd(V(M(q[0]),M(q[1]))); t.SetWidth(M(w)); t.SetLayer(l); t.SetNet(b.net(n)); t.SetLocked(True); b.b.Add(t)
tr('5V_T',[P(9.6,-21.4),P(9.6,-22.72),P(22.5,-22.72),P(22.5,-21)],.6)
ALL=[P(-19.2,-23.1),P(40.7,-23.1),P(40.7,-6),P(39.4,-5),P(39.4,.2),P(40.7,1),P(40.7,4.7),P(36.7,4.7),P(36.7,8.5),P(24.3,8.5),P(24.3,4.7),P(22.6,4.7),P(22.6,1),P(23.9,.2),P(23.9,-5),P(22.6,-6),P(22.6,-14.7),P(-19.2,-14.7)]
b.zone('GND',pcbnew.In1_Cu,ALL,0); b.zone('GND',Bt,ALL,0,solid=False); b.zone('GND',F,ALL,0,solid=False)
b.zone('5V',pcbnew.In2_Cu,[(P(x,y)) for x,y in((-19.1,-23),(40.6,-23),(40.6,-6.2),(38.8,-6.2),(38.8,1.2),(24.4,1.2),(24.4,-6.2),(22.7,-6.2),(22.7,-14.8),(-19.1,-14.8))],1)
print('chev',b.overlaps())
pcbnew.SaveBoard('reglette0.kicad_pcb',b.b); json.dump([dict(ref=p['ref'],val=p['val'],nets=p['nets'],fp=str(p['f'].GetFPIDAsString()),side=p['side']) for p in b.parts],open('reglette.json','w'))
