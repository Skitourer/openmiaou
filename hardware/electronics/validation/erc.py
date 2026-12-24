"""Contrôle électrique des 5 schémas, plus strict que l'ERC de KiCad ici : les symboles du projet sont tous « passifs ».
usage : python3 erc.py <dossier des .kicad_sch>"""
import re,sys,os,subprocess,tempfile
D=sys.argv[1]; N={}; V={}; err=[]; ok=0
for b in('arriere','avant','tete','reglette','charge','dock'):
    o=os.path.join(tempfile.mkdtemp(),b+'.net'); subprocess.run(['kicad-cli','sch','export','netlist','-o',o,os.path.join(D,b+'.kicad_sch')],check=True,capture_output=True); t=open(o).read()
    V.update({(b,r):v for r,v in re.findall(r'\(comp \(ref "([^"]+)"\)\s*\(value "([^"]+)"',t)})
    for m in re.finditer(r'\(net \(code "\d+"\) \(name "([^"]*)"\)(.*?)(?=\(net \(code|\Z)',t[t.index('(nets'):],re.S):
        if not m[1].startswith('unconnected'):
            for q in re.findall(r'\(node \(ref "([^"]*)"\) \(pin "([^"]*)"',m[2]): N[(b,)+q]=m[1].lstrip('/')
def chk(c,msg):
    global ok
    if c: ok+=1
    else: err.append(msg)
net=lambda b,r,p:N.get((b,r,str(p)))
# 1. aucune liaison à une seule broche
for b in('arriere','avant','tete','reglette','charge','dock'):
    c={}
    for (x,r,p),n in N.items():
        if x==b: c.setdefault(n,[]).append(r+'.'+p)
    for n,l in c.items(): chk(len(l)>1,f'{b}: liaison {n} à une seule broche {l}')
# 2. brochages relevés dans les notices
B=[('arriere','U1',{2:'V_SW',3:'GND',4:'GND',5:'5V'},'Pololu 2851'),('arriere','U3',{2:'3V3',3:'GND',4:'SDA',5:'SCL',9:'IMU_INT',10:'GND'},'Pololu 2798'),
('arriere','U4',{1:'GND',3:'GND',5:'5V',2:'LED_3V',4:'LED_5V'},'74AHCT1G125'),('avant','J6',{1:'M1_RX5',2:'M1_TX5',3:'GND',4:'V_M1'},'DDSM210 : TX, RX, masse, +'),('avant','J7',{1:'M2_RX5',2:'M2_TX5',3:'GND',4:'V_M2'},'DDSM210'),
('arriere','U2',{1:'M1_RX',0:'M1_TX',3:'M2_RX',2:'M2_TX',12:'PI_RX',13:'PI_TX',14:'SDA',15:'SCL',26:'VBAT_ADC',27:'VBUS_ADC'},'RP2350 fonctions UART/I2C/ADC'),
('reglette','J6',{1:'GND',2:'3V3_X',3:'SDA_X',4:'SCL_X'},'Qwiic : masse, 3,3 V, SDA, SCL'),
('reglette','F3',{1:'3V3',2:'3V3_X'},'fusible de l extension'),
('reglette','J3',{1:'3V3',3:'SDA_X',5:'SCL_X',2:'5V',4:'5V',6:'GND',8:'PI_TX',10:'PI_RX',7:'HEAD_RX',29:'HEAD_TX',12:'BCLK',35:'LRC',40:'DIN',11:'FAN_PWM',37:'PI_OFF'},'Pi 5 : UART0, UART2, I2S'),
('arriere','U5',{1:'VCAP',2:'GND',3:'5V',4:'5V_PI',5:'G11',6:'5V'},'LM74700 DBV : VCAP, GND, EN, CATHODE, GATE, ANODE'),
('arriere','Q11',{1:'5V',2:'5V',3:'5V',4:'G11',5:'5V_PI'},'AON6354 : source côté anode'),
('avant','U5',{1:'GND',2:'M1_TX',3:'GND',4:'M1_TXA',5:'5V'},'74AHCT1G125'),('avant','U6',{1:'GND',2:'M2_TX',3:'GND',4:'M2_TXA',5:'5V'},'74AHCT1G125'),
('avant','R29',{1:'M1_TXA',2:'M1_TX5'},'1 kOhm en série vers le moteur'),('avant','R30',{1:'M2_TXA',2:'M2_TX5'},'1 kOhm en série vers le moteur'),
('avant','Q1',{1:'VCOM',2:'VCOM',3:'VCOM',4:'G1',5:'VBAT'},'AON6407'),('avant','Q2',{1:'VCOM',2:'VCOM',3:'VCOM',4:'G1',5:'V_SW'},'AON6407'),
('avant','Q3',{1:'V_SW',2:'V_SW',3:'V_SW',4:'G3',5:'V_MOT'},'AON6407'),('avant','Q7',{1:'VC',2:'VC',3:'VC',4:'G7',5:'V_MOT'},'AON6407'),('avant','Q10',{1:'VC',2:'VC',3:'VC',4:'G7',5:'V_RM'},'AON6407'),
('charge','U1',{2:'VBUS',3:'VBUS',4:'BTST1',5:'REGN',8:'VDOCK',9:'VUSB',10:'ACDRV2',11:'ACDRV1',13:'CE',16:'TS',17:'ILIM',18:'BATP',19:'BTST2',20:'PROG',22:'VBAT',23:'VBAT',25:'SYS',26:'SW2',27:'GND',28:'SW1',29:'PMID'},'BQ25798 RQM'),
('charge','Q1',{1:'ACDRV1',2:'S1',3:'VUSB'},'AO3400A'),('charge','Q2',{1:'ACDRV1',2:'S1',3:'VBUS'},'AO3400A'),('charge','Q3',{1:'ACDRV2',2:'S2',3:'VDOCK'},'AO3400A'),('charge','Q4',{1:'ACDRV2',2:'S2',3:'VBUS'},'AO3400A'),
('tete','U1',{'D6':'TX','D7':'RX','D8':'SCK','D10':'MOSI','D0':'TOUCH_IN','GND':'GND','3V3':'3V3'},'XIAO ESP32-S3')]
for b,r,m,s in B:
    for p,n in m.items(): chk(net(b,r,p)==n,f'{b} {r}.{p} = {net(b,r,p)}, attendu {n} ({s})')
# 3. câbles et réglette entre cartes, broche à broche
for i in range(1,11): chk({'5V_PI':'5V'}.get(net('arriere','J1',i),net('arriere','J1',i))==net('reglette','J1',i),f'câble Pi broche {i}')
for i,(a,c) in enumerate((('5V','5V_T'),('GND','GND'),('TX','HEAD_TX'),('RX','HEAD_RX')),1): chk((net('tete','J5',i),net('reglette','J2',i))==(a,c),f'câble tête broche {i}')
for i in range(1,37): chk(net('arriere','H1',i)==net('avant','H1',i),f'réglette H1 broche {i}: {net("arriere","H1",i)} / {net("avant","H1",i)}')
for i in range(1,7):
    a,c=net('arriere','J2',i),net('charge','J1',i); chk({'VBAT_CH':'VBAT','NTC':'TS'}.get(a,a)==c,f'câble charge broche {i} : {a} / {c}')
chk(V.get(('charge','R1'))=='13k7' and {net('charge','R1',1),net('charge','R1',2)}=={'PROG','GND'},'charge R1 : 13,7 k attendu pour 3 éléments à 750 kHz')
for r,v,m in(('R2','100k','limite d entrée'),('R3','56k','limite d entrée'),('R4','9k31','arrêt à 0 et 45 °C, sonde 103AT'),('R5','432k','arrêt à 0 et 45 °C, sonde 103AT')): chk(V.get(('charge',r))==v,f'charge {r} = {V.get(("charge",r))}, attendu {v} ({m})')
chk('GND' in(net('charge','R9',1),net('charge','R9',2)) and 'CE' in(net('charge','R9',1),net('charge','R9',2)),'charge : CE en l air')
chk({n for (b,r,p),n in N.items() if b=='charge' and r[0]=='F'}==set(),'charge : fusible non prévu ici, il est sur la carte arrière (F7)')
# 4. commandes de puissance : état défini au repos
for b,g in(('avant','MOVE'),('arriere','HOLD'),('avant','ROUES_G')):
    chk(any(x==b and r[0]=='R' and n==g and 'GND' in(net(b,r,1),net(b,r,2)) for (x,r,p),n in N.items()),f'{g} sans rappel à la masse')
for b,q in(('avant','Q1'),('avant','Q3'),('avant','Q7')):
    g,s=net(b,q,4),net(b,q,1); chk(any(r[0]=='R' and x==b and {net(b,r,1),net(b,r,2)}=={g,s} for (x,r,p) in N),f'{q} sans résistance grille-source')
# 5. protections attendues
def fus(b,ref,p):
    n=net(b,ref,p); return any(x==b and r[0]=='F' and v==n for (x,r,q),v in N.items())
for b,r,p,w in(('avant','J2',2,'queue'),('avant','J3',2,'cou'),('avant','J4',2,'pattes'),('avant','J6',4,'roue gauche'),('avant','J7',4,'roue droite'),('avant','J11',1,'collier 5 V'),('reglette','J2',1,'tête 5 V'),('reglette','J5',1,'ventilateur 5 V'),('arriere','J2',6,'module de charge, + batterie')):
    chk(fus(b,r,p),f'{b} {r}.{p} ({w}) : départ sans protection propre')
chk(net('arriere','U2','5V')!='5V','arriere U2 : le 5 V du RP2350-Zero est relié à son USB, sans diode vers le 5 V du robot')
chk(net('avant','Q7','1')!='V_MOT' or net('avant','Q7','5')!='V_RM','avant Q7 : un seul P-MOS, sa diode interne laisse remonter le courant des roues poussées')
# 6. gamelle : brochage du TPS2552 (SLVS841), détecteurs en série, aucune liaison directe entre les broches du dock et la détection USB
for r,p in (('U1',{1:'VIN',2:'GND',3:'EN',4:'FAUTE',5:'ILIM',6:'5V_OUT'}),('J1',{'A5':'CC1','B5':'CC2','A9':'VBUS','B9':'VBUS','A12':'GND','B12':'GND','S1':'GND'}),('K1',{1:'CC1',2:'RD1'}),('K2',{1:'CC2',2:'RD2'}),('K3',{1:'EN_R',2:'DET'}),('P1',{1:'5V_OUT'}),('P2',{1:'DET'}),('P3',{1:'GND'}),('F1',{1:'VBUS',2:'VIN'})):
    for q,n in p.items(): chk(net('dock',r,q)==n,f'dock {r}.{q} = {net("dock",r,q)}, attendu {n}')
for r,v,ab in(('R1','5k1',{'RD1','GND'}),('R2','5k1',{'RD2','GND'}),('R3','15k',{'VIN','EN'}),('R4','100',{'EN','EN_R'}),('R5','20k',{'ILIM','GND'})): chk(V.get(('dock',r))==v and {net('dock',r,1),net('dock',r,2)}==ab,f'dock {r}')
for n in('CC1','CC2'): chk({r for (b,r,p),m in N.items() if b=='dock' and m==n}=={'J1','K1' if n=='CC1' else 'K2'},f'dock {n} : autre chose que la prise et son détecteur')
print(ok,'contrôles réussis,',len(err),'à traiter'); [print(' -',e) for e in err]
