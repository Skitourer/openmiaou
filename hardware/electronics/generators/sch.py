import json,re,sys,uuid,subprocess
S='/usr/share/kicad/symbols/'
def ext(lib,name):
    t=open(S+lib+'.kicad_sym').read(); i=t.index('(symbol "%s"'%name); d=0;q=False
    for j in range(i,len(t)):
        if t[j]=='"' and t[j-1]!='\\': q=not q
        if not q: d+=(t[j]=='(')-(t[j]==')')
        if d==0 and not q: break
    return t[i:j+1].replace('(symbol "%s"'%name,'(symbol "%s:%s"'%(lib,name),1)
def pins(sx):
    P={}
    for m in re.finditer(r'\(pin \w+ \w+\s*\(at ([-\d.]+) ([-\d.]+) (\d+)\)\s*\(length ([-\d.]+)\)(.*?)\(number "([^"]*)"',sx,re.S): P[m.group(6)]=(float(m.group(1)),float(m.group(2)),int(m.group(3)))
    return P
MAP=[(lambda p:p['ref'][:2]=='TP','Connector','TestPoint'),(lambda p:p['ref'][0]=='R','Device','R'),(lambda p:p['ref'][0]=='C' and 'CP' in p['fp'],'Device','C_Polarized'),(lambda p:p['ref'][0]=='C','Device','C'),(lambda p:p['ref'][0]=='F','Device','Polyfuse'),
 (lambda p:p['val'].startswith('SMF5'),'Device','D_Zener'),(lambda p:p['ref'][0]=='L','Device','L'),(lambda p:p['val']=='AO3400A','Device','Q_NMOS_GSD'),(lambda p:p['val'].startswith('BZT'),'Device','D_Zener'),(lambda p:p['val']=='1N4148W','Device','D'),(lambda p:p['val'].startswith('SMBJ'),'Device','D_Zener'),(lambda p:p['val']=='SS14','Device','D_Schottky'),(lambda p:p['val']=='BSS138','Device','Q_NMOS_GSD'),(lambda p:p['val']=='BAT54C','Device','D_Schottky_Dual_CommonCathode_AAK')]
def box(name,pn):
    k=list(pn); h=(len(k)+1)//2 if len(k)>8 else len(k); L=k[:h];R=k[h:]; w=12.7; H=2.54*(h+1)
    s='(symbol "robot:%s" (pin_names (offset 1.016)) (in_bom yes) (on_board yes)\n (property "Reference" "U" (at 0 %g 0) (effects (font (size 1.27 1.27))))\n (property "Value" "%s" (at 0 %g 0) (effects (font (size 1.27 1.27))))\n (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))\n (property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))\n (symbol "%s_0_1" (rectangle (start %g %g) (end %g %g) (stroke (width 0.254) (type default)) (fill (type background))))\n (symbol "%s_1_1"'%(name,H/2+2.54,name,-H/2-2.54,name,-w,H/2,w,-H/2,name)
    P={}
    for side,ks in((-1,L),(1,R)):
        for i,n in enumerate(ks):
            y=round(((h-1)/2-i)*2.54/1.27)*1.27; x=side*(w+2.54); a=0 if side<0 else 180; P[n]=(x,y,a)
            s+='\n (pin passive line (at %g %g %d) (length 2.54) (name "%s" (effects (font (size 1.27 1.27)))) (number "%s" (effects (font (size 1.27 1.27)))))'%(x,y,a,pn[n],n)
    return s+'))',P,H
BQ=dict(zip(range(1,30),'STAT VBUS VBUS BTST1 REGN DP DM VAC2 VAC1 ACDRV2 ACDRV1 QON CE SCL SDA TS ILIM_HIZ BATP BTST2 PROG INT BAT BAT SDRV SYS SW2 GND SW1 PMID'.split()))
TPB=dict(avant=(400,290),arriere=(245,215),tete=(15,215),reglette=(150,160),charge=(250,215),dock=(15,250))
def build(name,title,blocks,paper='A3'):
    parts={p['ref']:p for p in json.load(open(name+'.json')) if p['ref'][0]!='T' or p['ref'][:2]=='TP'}; root=str(uuid.uuid4()); lib={}; body=[]; used=set()
    u=lambda:str(uuid.uuid4())
    tps=[r for r in parts if r[:2]=='TP']; bx,by=TPB[name]; blocks=blocks+([(bx,by,'Points de mesure',5,tps)] if tps else [])
    for (bx,by,bt,cols,refs) in blocks:
        body.append('(text "%s" (at %g %g 0) (effects (font (size 2.5 2.5) bold) (justify left bottom)) (uuid %s))'%(bt,bx,by-9,u()))
        x,y,row=bx,by,0; c=0
        for r in refs:
            p=parts[r]; used.add(r); lb=None
            for f,l,s in MAP:
                if f(p):
                    lid=l+':'+s
                    if lid not in lib: sx=ext(l,s); lib[lid]=(sx,pins(sx))
                    P=lib[lid][1]; H=15.24; W=25.4; lb=1; break
            if not lb:
                nm=re.sub(r'[^A-Za-z0-9_.+-]+','_',p['val']) if len(p['nets'])>2 and r!='H1' else r
                nm=name+'_'+r; lid='robot:'+nm; order=sorted(p['nets'],key=lambda k:(not k.isdigit(),int(k) if k.isdigit() else 0,k)) if r!='U2' else list(p['nets'])
                nice={'U1':dict(zip('12345',('EN','VIN','GND','GND','VOUT'))),'U3':{'2':'VIN','3':'GND','4':'SDA','5':'SCL','9':'INT1','10':'GND'},'U4':dict(zip('12345',('OE','A','GND','Y','VCC')))} if name=='arriere' else {}
                lab={k:nice.get(r,{}).get(k,('GP'+k if r=='U2' and k.isdigit() else k)) for k in order}
                if p['val'] in('AON6407','AON6354'): lab={k:('S' if k in'123' else 'G' if k=='4' else 'D') for k in order}
                if p['val'].startswith('74AHCT'): lab=dict(zip('12345',('OE','A','GND','Y','VCC')))
                if p['val'].startswith('LM74700'): lab=dict(zip('123456',('VCAP','GND','EN','CATHODE','GATE','ANODE')))
                if p['val'].startswith('BQ25798'): lab={k:BQ[int(k)] for k in order}
                sx,P,H=box(nm,lab); lib[lid]=(sx,P); W=66
            if c==cols: c=0;x=bx;y+=row+10.16;row=0
            row=max(row,H); cx=round((x+W/2)/1.27)*1.27; cy=round((y+H/2)/1.27)*1.27; x+=W+5.08; c+=1
            sm=W<30; dy=4.2 if r[0] in 'DQ' else 1.6
            body.append('(symbol (lib_id "%s") (at %g %g 0) (unit 1) (in_bom yes) (on_board yes) (dnp no) (uuid %s)\n (property "Reference" "%s" (at %g %g 0) (effects (font (size 1.27 1.27)) (justify left)))\n (property "Value" "%s" (at %g %g 0) (effects (font (size 1.27 1.27)) (justify left)))\n (property "Footprint" "%s" (at %g %g 0) (effects (font (size 1.27 1.27)) hide))\n (property "Datasheet" "" (at %g %g 0) (effects (font (size 1.27 1.27)) hide))\n (instances (project "%s" (path "/%s" (reference "%s") (unit 1)))))'%(lid,cx,cy,u(),r,cx+(3 if sm else -12.7),cy-(dy if sm else H/2+1.5),p['val'],cx+(3 if sm else -12.7),cy+(dy if sm else H/2+2),p['fp'],cx,cy,cx,cy,name,root,r))
            for k,(px,py,a) in P.items():
                n=p['nets'].get(k); X,Y=cx+px,cy-py
                if n: 
                    ang={0:180,180:0,90:270,270:90}[a]; just='right' if ang in(180,270) else 'left'
                    body.append('(global_label "%s" (shape passive) (at %g %g %d) (effects (font (size 1.1 1.1)) (justify %s)) (uuid %s))'%(n,X,Y,ang,just,u()))
                else: body.append('(no_connect (at %g %g) (uuid %s))'%(X,Y,u()))
    miss=set(parts)-used; assert not miss,miss
    t='(kicad_sch (version 20230121) (generator robot)\n(uuid %s)\n(paper "%s")\n(title_block (title "%s") (date "2026-12-23") (rev "A") (comment 1 "Prototype : à relire par une personne qualifiée avant fabrication"))\n(lib_symbols\n%s)\n%s\n(sheet_instances (path "/" (page "1"))))'%(root,paper,title,'\n'.join(v[0] for v in lib.values()),'\n'.join(body))
    open(name+'.kicad_sch','w').write(t)
    subprocess.run(['kicad-cli','sch','export','pdf','-o',name+'-schema.pdf',name+'.kicad_sch'],capture_output=True)
    print(subprocess.run(['kicad-cli','sch','export','netlist','-o',name+'.net',name+'.kicad_sch'],capture_output=True,text=True).stderr[-300:])
    # comparaison schéma / carte
    import pcbnew
    b=pcbnew.LoadBoard(name+'.kicad_pcb'); pc={}
    for f in b.GetFootprints():
        for q in f.Pads():
            if q.GetNetname(): pc[(f.GetReference(),q.GetNumber())]=q.GetNetname()
    t=open(name+'.net').read(); sc={}
    for m in re.finditer(r'\(net \(code "\d+"\) \(name "([^"]*)"\)(.*?)(?=\(net \(code|\Z)',t[t.index('(nets'):],re.S):
        for q in re.finditer(r'\(node \(ref "([^"]*)"\) \(pin "([^"]*)"',m.group(2)): sc[q.groups()]=m.group(1).lstrip('/')
    sc={k:v for k,v in sc.items() if not v.startswith('unconnected')}
    print(name,'broches carte',len(pc),'schéma',len(sc),'écarts',[(k,pc.get(k),sc.get(k)) for k in set(pc)|set(sc) if pc.get(k)!=sc.get(k)][:12])
T=sys.argv[1:] or ['arriere','avant','tete','reglette']
if 'arriere' in T: build('arriere','Carte maison, partie arrière',[(15,25,'1. 5 V : convertisseur, marche/veille',1,['U1']),(15,62,'',4,['Q5','R6','R7','D4','Q6','R8','C5']),
 (150,25,'2. 5 V vers le Pi, sans retour (diode idéale)',2,['Q11','U5']),(150,62,'',5,['C12','C13','D8','F7']),
 (15,118,'3. Microcontrôleur',1,['U2']),(90,118,'4. Mesures, bus et son niveau',5,['R9','R10','C4','R11','R12','R13','R14','R15','R16','R20','R17','R18','C6']),
 (245,118,'5. Équilibre et collier',2,['U3','U4','R19']),(15,212,'6. Liaisons : carte avant, Raspberry Pi, carte de charge',3,['H1','J1','J2'])])
if 'avant' in T: build('avant','Carte maison, face avant',[(15,25,'1. Batterie et liaison vers la carte arrière',2,['J1','H1']),
 (165,25,'2. Interrupteur général (batterie vers V_SW)',2,['Q1','Q2']),(165,58,'',5,['R1','D2','C2','R2']),
 (165,95,'3. Moteurs et servos, coupés par défaut (MOVE)',1,['Q3']),(240,95,'',5,['R3','D3','C3','C10','R4','Q4','R5','C1','D1']),
 (165,155,'4. Roues : coupure séparée, bloquée quand le chargeur est branché',2,['Q7','Q10']),(165,190,'',7,['R21','C7','C11','D5','R22','Q8','D6','R23','R24','R25','R26','Q9','D7']),
 (400,25,'5. Fusibles réarmables, un par branche',3,['F1','F2','F3','F4','F5','F6']),(400,80,'6. Branches des servos',2,['J2','J3','J4']),
 (400,140,'7. Moteurs-roues, signaux en 5 V',2,['J6','J7','U5','U6']),(400,210,'',4,['R27','R29','C8','R28','R30','C9']),
 (15,110,'8. Charge, sonde, capteur, collier, boutons, caresse',2,['J9','J8','J5','J11','J12','J10'])],'A2')
if 'tete' in T: build('tete','Carte de tête',[(15,25,'1. Microcontrôleur et liaison avec le Pi',2,['U1','J5']),(170,25,'2. Alimentation, remise à zéro, toucher',4,['D1','C1','C3','R1','C2','R2']),(15,85,'3. Écrans des yeux',2,['J1','J2']),(170,85,'4. Oreilles et caresse',3,['J3','J4','J6'])],'A3')
if 'reglette' in T: build('reglette','Réglette du Raspberry Pi',[(15,30,'1. Broches du Pi et câble vers la carte maison',2,['J3','J1']),(15,110,'2. Tête, ampli et réserve 5 V',4,['J2','J4','C1','C2']),(15,190,'3. Ventilateur d\'extraction : tourne par défaut, ralenti par le Pi',5,['J5','Q1','R1','D1']),(150,110,'4. Fusibles réarmables',2,['F1','F2'])],'A3')

if 'charge' in T: build('charge','Carte de charge 3S (BQ25798)',[(15,25,'1. Entrées USB-C et dock : une seule passe à la fois',4,['Q1','Q2','Q3','Q4','D1','D2','D3','D4','C20','C21']),(150,25,'2. Chargeur',2,['U1','J1']),(300,25,'3. Bobine et condensateurs de tête',3,['L1','C17','C18','C19','C13','C14','C15']),
 (15,150,'4. Réservoirs',7,['C11','C12','C1','C2','C3','C16','C4','C5','C6','C7','C8','C9','C10']),(250,130,'5. Réglages : 3 éléments 12,6 V, entrée 1 A, sonde 10 k type 103AT',5,['R1','R2','R3','R4','R5','R6','R7','R8','R9'])])

if 'dock' in T: build('dock','Carte de la gamelle : 0 V sans le robot',[(15,25,'1. Chargeur USB-C : il reste à 0 V tant que K1 et K2 sont ouverts',3,['J1','K1','K2']),(15,85,'',2,['R1','R2']),(230,25,'2. Interrupteur limité à 1,3 A, coupé par défaut',2,['F1','U1']),(230,85,'',5,['C1','C2','R3','R5','C5','C3','C4','D1']),
 (15,150,'3. Reconnaissance du robot : aimant (K3) et résistance de 1 k dans le robot',2,['K3','R4','P2','D2']),(230,170,'4. Broches et voyants',2,['P1','P3']),(230,215,'',4,['R6','D3','R7','D4'])])
