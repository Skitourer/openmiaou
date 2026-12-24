# Carte de la gamelle : 0 V partout tant que l'aimant du robot n'est pas là (reeds K1, K2, K3)
from lib import *
import json
b=Bd('dock',2); P=lambda x,y:(x+50,50-y); F,Bt=pcbnew.F_Cu,pcbnew.B_Cu
b.outline([P(-26,-13.5),P(26,-13.5),P(26,13.5),P(-26,13.5)])
b.put('J1','Connector_USB:USB_C_Receptacle_GCT_USB4125-xx-x_6P_TopMnt_Horizontal','USB4125-GF-A (USB-C, 6 broches)',P(-18,-10.7),0,nets={'A5':'CC1','B5':'CC2','A9':'VBUS','B9':'VBUS','A12':'GND','B12':'GND','S1':'GND'})
def reed(): return b.custom('Reed_KSK-1A66_P20',[(1,-10,0,'t',2,2,1.0),(2,10,0,'t',2,2,1.0)],(-7,-1.15,7,1.15))
for r,y,n1,n2 in(('K1',-1,'CC1','RD1'),('K2',-4.5,'CC2','RD2'),('K3',-8,'EN_R','DET')): b.put(r,reed(),'KSK-1A66-1015',P(0,y),0,'B',nets={'1':n1,'2':n2})
def rec(): return b.custom('Douille_R100',[(1,0,0,'t',3.2,3.2,1.8)],(-1.7,-1.7,1.7,1.7))
for r,x,n,v in(('P1',17,'5V_OUT','S-100 et R-100 (5 V)'),('P2',0,'DET','S-100 et R-100 (détection)'),('P3',-17,'GND','S-100 et R-100 (masse)')): b.put(r,rec(),v,P(x,4),0,nets={'1':n})
b.put('U1','Package_TO_SOT_SMD:SOT-23-6','TPS2552DBVR-1',P(19.5,-4.5),0,nets={'1':'VIN','2':'GND','3':'EN','4':'FAUTE','5':'ILIM','6':'5V_OUT'})
b.put('F1','Fuse:Fuse_1812_4532Metric','MF-MSMF200/16X-2 (2 A)',P(-8.5,9.8),0,nets={'1':'VBUS','2':'VIN'})
S=[('R1','R','5k1','RD1','GND',12.9,-.6,90),('R2','R','5k1','RD2','GND',12.9,-5.0,90),('R3','R','15k','VIN','EN',4.2,10.6,0),('R4','R','100','EN','EN_R',4.2,8.6,0),('R5','R','20k','ILIM','GND',23.6,-7.4,0),
('R6','R','1k5','5V_OUT','LED_V',10.6,8.2,0),('R7','R','1k5','VIN','LED_R',10.6,11.6,0),
('C1','C8','4u7 25V','VIN','GND',15.6,-10.8,0),('C2','C','100n','VIN','GND',15.4,-7.6,180),('C3','C','1u 25V','5V_OUT','GND',22.6,.2,0),('C4','C','100n','5V_OUT','GND',22.6,-1.6,0),('C5','C','10n','EN','GND',20.2,-7.9,0)]
S=[s for s in S]
for r,f,v,n1,n2,x,y,a in S: b.put(r,f,v,P(x,y),a,nets={'1':n1,'2':n2})
b.put('D1','Diode_SMD:D_SMF','SMF5.0A',P(21.6,7.6),0,nets={'1':'5V_OUT','2':'GND'})
b.put('D2','Diode_SMD:D_SOD-323','PESD5V0S1BA',P(-3.8,5.2),90,nets={'1':'DET','2':'GND'})
b.put('R8','R','0','DET','DET_R',3.8,4.8,-90,nets={'1':'DET','2':'DET_R'}) if 0 else None
b.put('D3','LED_SMD:LED_0603_1608Metric','LED verte (charge)',P(14.4,8.2),180,nets={'1':'GND','2':'LED_V'})
b.put('D4','LED_SMD:LED_0603_1608Metric','LED rouge (défaut)',P(14.4,11.6),180,nets={'1':'FAUTE','2':'LED_R'})
for i,(x,y) in enumerate(((-23.2,10.7),(23.2,11.2),(23.2,-11.2),(-9.6,-11.4))):
    h=b.custom('Vis_M2.5',[],None,[(0,0,2.7)]); b.put('T%d'%(i+1),h,'M2,5',P(x,y))
    k=pcbnew.ZONE(b.b); k.SetIsRuleArea(True); k.SetDoNotAllowTracks(True); k.SetDoNotAllowVias(True); k.SetDoNotAllowCopperPour(True); k.SetDoNotAllowPads(False); k.SetDoNotAllowFootprints(False)
    ls=pcbnew.LSET(); [ls.AddLayer(q) for q in(F,Bt)]; k.SetLayerSet(ls); o=k.Outline(); o.NewOutline(); [o.Append(M(x+50+2.5*math.cos(a*math.pi/12)),M(50-y+2.5*math.sin(a*math.pi/12))) for a in range(24)]; b.b.Add(k)
A=[P(-25.6,-13.1),P(25.6,-13.1),P(25.6,13.1),P(-25.6,13.1)]
for l in(Bt,F): b.zone('GND',l,A,0,solid=False)
b.text('GAMELLE  0 V sans le robot',P(-13,12.4),1); b.text('5 V',P(17,.9),1); b.text('DET',P(0,1.2),.8); b.text('MASSE',P(-17,.9),1)
if __name__=='__main__':
    print('chev',b.overlaps()); pcbnew.SaveBoard('dock0.kicad_pcb',b.b); json.dump([dict(ref=p['ref'],val=p['val'],nets=p['nets'],fp=str(p['f'].GetFPIDAsString()),side=p['side']) for p in b.parts],open('dock.json','w'))
