from lib import *
b=Bd('arriere',4); P=lambda x,y:(x+50,50-y)
F,Bt,I1,I2=pcbnew.F_Cu,pcbnew.B_Cu,pcbnew.In1_Cu,pcbnew.In2_Cu
b.outline([P(-26.3,-30.8),P(26.3,-30.8),P(26.3,2.2),P(-26.3,2.2)])
# H1 : réglette coudée soudée aux deux cartes
from h1 import h1nets
if __name__=='__main__':
    h=b.put('H1','Connector_PinHeader_2.54mm:PinHeader_2x18_P2.54mm_Horizontal','2x18 coudée 2,54',P(0,-25),-90,'B')
    b.centre(h,P(0,-25.49)); print('H1 bbox',[round(v/1e6-50,2) for v in(h.GetBoundingBox(False,False).GetX(),h.GetBoundingBox(False,False).GetBottom())])
    b.parts[-1]['nets']=h1nets(b,h,50+26.76)
    # Pi
    f=b.put('J1',ph(10),'JST PH 10 (Pi)',P(0,-2),90,nets={str(i+1):n for i,n in enumerate(['GND','PI_OFF','PI_TX','PI_RX','GND','GND','GND','5V_PI','5V_PI','5V_PI'])}); b.centre(f,P(-4.1,-11))
    # Module 5 V : vue de dessus Pololu, broches vers l'avant
    pins=[(n,5.73+2.54*i-8.9,10.15-1.27,'t',1.7,1.7,1.02) for i,n in enumerate(['1','2','3','4','5'])]
    f=b.custom('Pololu_D24V50F5',pins,(-8.9,-10.15,8.9,10.15),[(-6.7,7.95,2.2),(6.75,-7.95,2.2)])
    b.put('U1',f,'Pololu D24V50F5',P(14.6,-12.15),0,nets={'1':'EN5','2':'V_SW','3':'GND','4':'GND','5':'5V'})
    # RP2350-Zero dessous, USB vers l'arrière
    L=['5V','GND','3V3','29','28','27','26','15','14'];pp=[]
    for i,n in enumerate(L): pp.append((n,-9.2,-11.75+1.59+2.54*i,'s',2.2,1.6,0))
    for i in range(9): pp.append((str(i),9.2,-11.75+1.59+2.54*i,'s',2.2,1.6,0))
    for i,n in enumerate(['13','12','11','10','9']): pp.append((n,-5.08+2.54*i,11.9,'s',1.5,2.2,0))
    f=b.custom('RP2350_Zero',pp,(-9,-11.75,9,11.75))
    gp={'5V':'5V_U','GND':'GND','3V3':'3V3','29':'IMU_INT','28':'PI_OFF','27':'VBUS_ADC','26':'VBAT_ADC','15':'SCL','14':'SDA','13':'PI_TX','12':'PI_RX','11':'ROUES','10':'TOF_LP','9':'TOUCH_IN','8':'LED_3V','7':'BTN_IN','6':'HOLD','5':'MOVE','4':'BUS_IO','3':'M2_RX','2':'M2_TX','1':'M1_RX','0':'M1_TX'}
    b.put('U2',f,'Waveshare RP2350-Zero',P(-15.5,-9.3),180,'B',nets=gp)
    # Centrale inertielle dessous
    pp=[(i+1,-5.08,-10.16+2.54*i,'t',1.6,1.6,1.0) for i in range(9)]+[(10+i,5.08,-5.08+2.54*i,'t',1.6,1.6,1.0) for i in range(5)]
    f=b.custom('Pololu_2798',pp,(-6.35,-11.43,6.35,11.43))
    b.put('U3',f,'Pololu 2798 (LSM6DSO)',P(13.7,-4.15),90,'B',nets={'2':'3V3','3':'GND','4':'SDA','5':'SCL','9':'IMU_INT','10':'GND'})
    p={q.GetNumber():(round(q.GetPosition().x/1e6-50,2),round(50-q.GetPosition().y/1e6,2)) for q in f.Pads()}; print('IMU',p['1'],p['9'],p['10'])
    # Puissance dessus gauche
    so=lambda g:{'1':'VCOM','2':'VCOM','3':'VCOM','4':g}
    q1={'1':'VCOM','2':'VCOM','3':'VCOM','4':'G1','5':'VBAT','6':'VBAT','7':'VBAT','8':'VBAT'}
    # Diode idéale : un chargeur branché sur le Pi ne remonte pas vers le robot
    b.put('Q11','DFN','AON6354',P(2.2,-14.5),180,nets={'1':'5V','2':'5V','3':'5V','4':'G11','5':'5V_PI'})
    b.put('U5','S26','LM74700QDBVRQ1',P(1.4,-6.7),0,nets={'1':'VCAP','2':'GND','3':'5V','4':'5V_PI','5':'G11','6':'5V'})
    b.put('C12','C','100n 50V',P(1.4,-4.3),0,nets={'1':'5V','2':'VCAP'}); b.put('C13','C8','22u 10V',P(.5,-10.1),0,nets={'1':'5V_PI','2':'GND'})
    b.put('D8','SMA','SS14',P(-12.0,-10.6),0,nets={'1':'5V_U','2':'5V'}); b.put('F7','F','MF-MSMF110/24X-2 (1,1 A)',P(-11.5,-15.2),0,nets={'1':'VBAT','2':'VBAT_CH'})
    def tr(n,l,w,*pts):
        for p,q in zip(pts,pts[1:]):
            t=pcbnew.PCB_TRACK(b.b); p,q=P(*p),P(*q); t.SetStart(V(M(p[0]),M(p[1]))); t.SetEnd(V(M(q[0]),M(q[1]))); t.SetWidth(M(w)); t.SetLayer(l); t.SetNet(b.net(n)); t.SetLocked(True); b.b.Add(t)
    tr('V_SW',I2,1.6,(-16.51,-24.21),(-16.51,-22.35)); tr('V_SW',I2,1.6,(-13.97,-24.21),(-13.97,-22.35)); tr('V_SW',I2,1.7,(-16.51,-22.35),(8.0,-22.35))
    for l in(I2,F): tr('V_SW',l,1.1,(7.0,-22.6),(13.97,-22.6),(13.97,-21.03))
    tr('5V',F,3.0,(21.6,-21.0),(21.6,-17.2),(6.3,-17.2),(6.3,-15.2)); tr('5V',Bt,2.0,(21.6,-21.0),(24.6,-21.0))
    for l in(F,I2): tr('5V_PI',l,2.2,(1.7,-14.5),(-1.9,-14.5),(-1.9,-4.0),(-4.1,-4.0)); tr('5V_PI',l,1.2,(-4.1,-2),(-4.1,-6))
    def tv(n,l,a,c): tr(n,l,.25,a,c); VIA.append((n,)+c)
    VIA=[]; tv('GND',F,(.26,-6.7),(1.4,-6.7)); tv('GND',Bt,(5.42,-5.7),(5.42,-4.9)); tr('GND',Bt,.25,(5.42,-4.9),(5.38,-4.1))
    b.zone('V_MOT',F,[P(-12.7,-27.8),P(-5.1,-27.8),P(-5.1,-23.2),P(-12.7,-23.2)],3)
    for i,(n,x,y) in enumerate((('GND',-24.2,-21.6),('V_SW',-20.2,-21.6),('V_MOT',-15.6,-21.6),('5V',-11.4,-21.6),('VBAT',-24.2,-18.2),('3V3',-19.8,-18.2),('MOVE',-24.0,-14.8),('HOLD',-19.6,-14.8),('PI_OFF',-23.6,-11.4))): b.tp('TP%d'%(i+1),n,P(x,y))
    f=b.put('J2',J+'PH_B6B-PH-SM4-TB_1x06-1MP_P2.00mm_Vertical','JST PH 6 (module de charge)',P(-17,-2.6),0,nets={'1':'VUSB','2':'VDOCK','3':'GND','4':'GND','5':'NTC','6':'VBAT_CH','MP':'GND'})
    x=f.GetBoundingBox(False,False); print('J2',[round(v/1e6,2) for v in(x.GetX()-50e6,50e6-x.GetBottom(),x.GetRight()-50e6,50e6-x.GetY())])
    # Petits composants, dessous droite
    S=[('R1','R','100k','VCOM','G1'),('D2','DZ','BZT52C12','VCOM','G1'),('C2','C','100n','VCOM','G1'),('R2','R','22k','G1','SW'),
       ('R3','R','100k','V_SW','G3'),('D3','DZ','BZT52C12','V_SW','G3'),('C3','C','100n','V_SW','G3'),('R4','R','10k','G3','G3D'),
       ('R5','R','4k7','MOVE','GND'),('R6','R','100k','V_SW','G5'),('R7','R','47k','G5','GND'),('R8','R','4k7','HOLD','GND'),
       ('R9','R','100k','V_SW','VBAT_ADC'),('R10','R','27k','VBAT_ADC','GND'),('C4','C','100n','VBAT_ADC','GND'),
       ('R11','R','100k','VBUS_S','VBUS_ADC'),('R12','R','150k','VBUS_ADC','GND'),('R13','R','2k2','3V3','SDA'),('R14','R','2k2','3V3','SCL'),
       ('R15','R','220','BUS_IO','BUS'),('R16','R','10k','3V3','BUS'),('R17','R','1M','TOUCH_IN','GND'),('R18','R','1k','TOUCH_IN','TOUCH'),
       ('R19','R','330','LED_5V','LED'),('C5','C','100n','5V','GND'),('C6','C8','10u','3V3','GND'),('R20','R','10k','3V3','PI_OFF')]
    pos={}
    # rangée A (y -19.4..-11) et rangée B sous la centrale (y -7.6..-0.7)
    grid=dict(R1=(-1,0),)
    xs=[4.6+3.15*i for i in range(7)]
    ya=[-19.0,-17.4,-15.8]; yb=[-7.4,-5.8,-4.2,-2.6,-1.0]
    order_a=['R2','R1','C2','R15','R16','R4','R3','C3','R19','C5']
    pos=dict(R2=(4.6,-17.3),R1=(4.6,-15.75),C2=(4.6,-14.2),R15=(7.75,-17.3),R16=(10.9,-17.3),C5=(14.05,-17.3),R18=(7.75,-15.75),R17=(10.9,-15.75),R3=(14.05,-15.75),
      C3=(14.05,-14.2),R4=(10.9,-14.2),R19=(7.75,-14.2),D2=(22.6,-12.2),D3=(17.7,-12.2),
      R9=(4.6,-7.3),R10=(4.6,-5.7),C4=(4.6,-4.1),C6=(4.9,-1.2),R11=(7.75,-7.3),R12=(7.75,-5.7),R20=(7.75,-4.1),R13=(10.9,-7.3),R14=(10.9,-5.7),R8=(10.9,-4.1),R5=(10.9,-2.5),R6=(14.05,-7.3),R7=(14.05,-5.7))
    S=[q for q in S if q[0] not in('R1','D2','C2','R2','R3','D3','C3','R4','R5')]
    for r,k,v,n1,n2 in S: b.put(r,k,v,P(*pos[r]),0,'B',nets={'1':n1,'2':n2})
    fet=lambda g,d:{'1':g,'2':'GND','3':d}
    b.put('Q5','S23','BSS138',P(15.6,-3.0),0,'B',nets=fet('G5','EN5'))
    b.put('Q6','S23','BSS138',P(17.2,-6.7),0,'B',nets=fet('HOLD','G5'))
    b.put('D4','S23','BAT54C',P(0.3,-16.6),180,'B',nets={'1':'G5','2':'BTN_IN','3':'BTN'})
    b.put('U4','S25','74AHCT1G125',P(12.4,-11.7),0,'B',nets={'1':'GND','2':'LED_3V','3':'GND','4':'LED_5V','5':'5V'})
    ALL=[P(-26,-30.5),P(26,-30.5),P(26,1.9),P(-26,1.9)]
    for l,q in((I1,True),(I2,False),(Bt,False),(F,False)): b.zone('GND',l,ALL,0,solid=q)
    VIA+=[('V_SW',x,-22.45) for x in(6.0,7.0,8.0)]+[('5V_PI',x,y) for x in(-1.3,-2.4) for y in(-15.1,-13.9)]
    for n,x,y in VIA:
        v=pcbnew.PCB_VIA(b.b); v.SetPosition(V(M(x+50),M(50-y))); v.SetWidth(M(.6 if n=='GND' else .7)); v.SetDrill(M(.3 if n=='GND' else .35)); v.SetNet(b.net(n)); b.b.Add(v)
    print('chevauchements',b.overlaps())
    pcbnew.SaveBoard('arriere0.kicad_pcb',b.b); import json; json.dump([dict(ref=p['ref'],val=p['val'],nets=p['nets'],fp=str(p['f'].GetFPIDAsString()),side=p['side']) for p in b.parts],open('arriere.json','w'))
