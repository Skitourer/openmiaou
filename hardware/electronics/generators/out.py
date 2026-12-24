import json,subprocess,os,shutil,csv,re,collections,zipfile
D='build/boards/'
N={'arriere':('carte-maison-arriere',4),'avant':('carte-maison-avant',4),'tete':('carte-de-tete',2),'reglette':('reglette-du-pi',4),'charge':('carte-de-charge',4),'dock':('carte-de-la-gamelle',2)}
bom=[]
for k,(nm,l) in N.items():
    g='build/pcb/g/'+nm; shutil.rmtree(g,ignore_errors=True); os.makedirs(g)
    cu='F.Cu,'+''.join('In%d.Cu,'%i for i in range(1,l-1))+'B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.SilkS,B.SilkS,Edge.Cuts'
    r=lambda *a:subprocess.run(a,check=True,capture_output=True)
    r('kicad-cli','pcb','export','gerbers','--subtract-soldermask','-l',cu,'-o',g+'/',k+'.kicad_pcb')
    r('kicad-cli','pcb','export','drill','--excellon-separate-th','-o',g+'/',k+'.kicad_pcb')
    r('kicad-cli','pcb','export','pos','--format','csv','--units','mm','-o',D+nm+'-positions.csv',k+'.kicad_pcb')
    with zipfile.ZipFile(D+nm+'-gerbers.zip','w',zipfile.ZIP_DEFLATED) as z: [z.write(g+'/'+f,f) for f in sorted(os.listdir(g))]
    print(nm,len(os.listdir(g)))
    shutil.copy(k+'-schema.pdf',D+nm+'-schema.pdf')
    for s,t in(('F','dessus'),('B','dessous')):
        if os.path.exists(f'{k}.{s}.png'): shutil.copy(f'{k}.{s}.png',D+f'{nm}-{t}.png')
    for e in('kicad_pcb','kicad_sch'): shutil.copy(f'{k}.{e}',D+'sources/')
    c=collections.OrderedDict()
    for p in [q for q in json.load(open(k+'.json')) if q['ref'][0]!='T']: c.setdefault((p['val'],p['fp'],p['side']),[]).append(p['ref'])
    bom+=[(nm,' '.join(v),len(v),a,f.split(':')[-1],'dessus' if s in('F','T') else 'dessous') for (a,f,s),v in c.items()]
X={'KSK-1A66-1015':('Standex KSK-1A66-1015 (contact reed, 10 à 15 AT)',''),'TPS2552DBVR-1':('Texas Instruments TPS2552DBVR-1',''),'USB4125-GF-A':('GCT USB4125-GF-A',''),'S-100 et R-100':('Smiths Interconnect (IDI) S-100, ressort léger, avec douille R-100',''),'PESD5V0S1BA':('Nexperia PESD5V0S1BA','5 V'),'4u7 25V':('céramique X7R','25 V'),'BQ25798RQMR':('Texas Instruments BQ25798RQMR','24 V'),'2,2 uH XAL4030-222':('Coilcraft XAL4030-222MEB',''),'SMF5.0A':('Littelfuse SMF5.0A','5 V'),'BZT52C10':('BZT52C10 (Diodes Inc. BZT52C10-7-F)','10 V'),'10u 25V':('céramique X7R','25 V'),'10u 16V':('céramique X7R','16 V'),'4u7 10V':('céramique X5R ou X7R','10 V'),
'AON6407':('Alpha & Omega AON6407','30 V'),'AON6354':('Alpha & Omega AON6354','30 V'),'LM74700QDBVRQ1':('Texas Instruments LM74700QDBVRQ1',''),'SS14':('SS14 (tous fabricants)','40 V 1 A'),
'BSS138':('onsemi BSS138','50 V'),'BAT54C':('Nexperia BAT54C','30 V'),'74AHCT1G125':('Texas Instruments SN74AHCT1G125DBVR','5 V'),'BZT52C12':('BZT52C12 (Diodes Inc. BZT52C12-7-F)','12 V'),
'SMBJ13A':('Littelfuse SMBJ13A','13 V'),'SMBJ15A':('Littelfuse SMBJ15A','15 V'),'AO3400A':('Alpha & Omega AO3400A','30 V'),'1N4148W':('Diodes Inc. 1N4148W-7-F','100 V'),
'100u 25V':('électrolytique CMS 105 °C','25 V'),'100u 16V':('électrolytique CMS 105 °C','16 V'),'22u 10V':('céramique X5R ou X7R','10 V'),'10u':('céramique X5R ou X7R','16 V'),
'XT30 (batterie)':('Amass XT30UPB-M','')}
def ref(v,f):
    if v.split(' (')[0] in X: return X[v.split(' (')[0]]
    if v in X: return X[v]
    if v.startswith('MF-'): return 'Bourns '+v.split(' (')[0],re.search(r'/(\d+)X',v)[1]+' V' if '/' in v else '15 V'
    m=re.search(r'JST_(?:PH|ZH)_([A-Z0-9-]+)',f)
    if m: return 'JST '+m[1],''
    if f.startswith('R_'): return 'résistance 1 %, 0,1 W',''
    if f.startswith('C_'): return 'céramique X7R','50 V'
    if f.startswith('Molex'): return 'Molex 5267-03A (22-03-5035)',''
    return '',''
bom=[b[:4]+ref(b[3],b[4])+b[4:] for b in bom]
w=csv.writer(open(D+'liste-composants.csv','w',encoding='utf-8-sig'),delimiter=';'); w.writerow(['Carte','Repères','Quantité','Composant','Référence fabricant ou type','Tension mini','Empreinte','Face']); w.writerows(bom)
print(len(bom)); [print(*b,sep=' | ') for b in bom]
