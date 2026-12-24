from lib import *
import json
b=Bd('tete',2); P=lambda x,y:(x+50,50-y)
F,Bt=pcbnew.F_Cu,pcbnew.B_Cu
b.outline([P(-15.8,-19),P(15.8,-19),P(15.8,18),P(-15.8,18)])
L=['D0','D1','D2','D3','D4','D5','D6'];R=['5V','GND','3V3','D10','D9','D8','D7']
pp=[(n,-8.9,-7.62+2.54*i,'s',2.6,1.6,0) for i,n in enumerate(L)]+[(n,8.9,-7.62+2.54*i,'s',2.6,1.6,0) for i,n in enumerate(R)]
f=b.custom('XIAO_ESP32S3_Plus',pp,(-8.9,-10.5,8.9,10.5))
b.put('U1',f,'Seeed XIAO ESP32-S3 Plus',P(0,4.2),0,nets=dict(D0='TOUCH_IN',D1='SERVO_G',D2='SERVO_D',D3='DC',D4='CS_G',D5='CS_D',D6='TX',D7='RX',D8='SCK',D9='BL',D10='MOSI',**{'5V':'5V_X','GND':'GND','3V3':'3V3'}))
def eye(ref,x,s,nets):
    # 2 colonnes de 4, pas de 2,54 x 2 ; ordre de l'écran : VCC GND DIN CLK CS DC RST BL
    p=[(i+1,(-1.27 if i%2==0 else 1.27),-3.3+2.2*(i//2),'t',1.5,1.5,.85) for i in range(8)]
    f=b.custom('Fils_ecran_8',p,(-2.4,-4.5,2.4,4.5)); b.put(ref,f,'8 fils soudés (écran)',P(x,-13.5),0,nets=nets)
def nt(cs): return {'1':'3V3','2':'GND','3':'MOSI','4':'SCK','5':cs,'6':'DC','7':'RST','8':'BL'}
eye('J1',-12.7,0,nt('CS_G')); eye('J2',12.7,0,nt('CS_D'))
for r,x,n in(('J3',-12,'SERVO_G'),('J4',12,'SERVO_D')):
    f=b.put(r,'Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical','barrette 3 (oreille)',P(x,15.4),90,'B',nets={'1':n,'2':'5V','3':'GND'}); b.centre(f,P(x,15.4))
f=b.put('J5',ph(4),'JST PH 4 (liaison Pi)',P(4,-14.5),0,'B',nets={'1':'5V','2':'GND','3':'TX','4':'RX'}); b.centre(f,P(4,-14))
f=b.put('J6',J+'PH_S2B-PH-SM4-TB_1x02-1MP_P2.00mm_Horizontal','JST PH 2 couchée (caresse)',P(-5,-14.0),0,nets={'1':'TOUCH','2':'GND','MP':'GND'}); print('J6',[round(v/1e6-50,2) for v in(f.GetBoundingBox(False,False).GetX(),f.GetBoundingBox(False,False).GetRight())],[round(50-v/1e6,2) for v in(f.GetBoundingBox(False,False).GetY(),f.GetBoundingBox(False,False).GetBottom())])
b.put('C1','CP','100u 16V',P(-5.2,-14),90,'B',nets={'1':'5V','2':'GND'})
b.put('D1','SMA','SS14',P(6.3,-9.6),0,nets={'1':'5V_X','2':'5V'})
for r,v,x,y,a,c in(('R1','10k',-7.8,-7.9,'3V3','RST'),('C2','100n',-4.7,-7.9,'RST','GND'),('R2','1k',-1.6,-7.9,'TOUCH','TOUCH_IN'),('C3','10u',0,16.4,'3V3','GND')): b.put(r,'R' if r[0]=='R' else ('C8' if r=='C3' else 'C'),v,P(x,y),0,nets={'1':a,'2':c})
for i,(n,x,y) in enumerate((('GND',-6,10),('5V',0,10),('3V3',6,10),('TX',-3,5.5),('RX',3,5.5))): b.tp('TP%d'%(i+1),n,P(x,y),'B')
for i,(x,y) in enumerate(((13.5,7.4),(-13.5,2))):
    f=b.custom('Vis_M2',[],None,[(0,0,2.4)]); b.put('T%d'%(i+1),f,'M2',P(x,y))
    k=pcbnew.ZONE(b.b); k.SetIsRuleArea(True); k.SetDoNotAllowTracks(True); k.SetDoNotAllowVias(True); k.SetDoNotAllowCopperPour(True); k.SetDoNotAllowPads(False); k.SetDoNotAllowFootprints(False); ls=pcbnew.LSET(); [ls.AddLayer(q) for q in(F,Bt)]; k.SetLayerSet(ls)
    o=k.Outline(); o.NewOutline(); [o.Append(M(x+50+2.2*math.cos(a*math.pi/12)),M(50-y+2.2*math.sin(a*math.pi/12))) for a in range(24)]; b.b.Add(k)
ALL=[P(-15.5,-18.7),P(15.5,-18.7),P(15.5,17.7),P(-15.5,17.7)]
b.zone('GND',Bt,ALL,0,solid=False); b.zone('GND',F,ALL,0,solid=False)
print('chev',b.overlaps())
pcbnew.SaveBoard('tete0.kicad_pcb',b.b); json.dump([dict(ref=p['ref'],val=p['val'],nets=p['nets'],fp=str(p['f'].GetFPIDAsString()),side=p['side']) for p in b.parts],open('tete.json','w'))
