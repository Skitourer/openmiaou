import math,pcbnew,sys,re,collections
n=sys.argv[1]
b=pcbnew.LoadBoard(n+'0.kicad_pcb'); have={(v.GetPosition().x//1000,v.GetPosition().y//1000) for v in b.GetTracks() if v.GetClass()=='PCB_VIA'}
t=open(n+'.ses').read(); res=float(re.search(r'\(routes\s*\(resolution um (\d+)\)',t).group(1)); k=0
sc=lambda v:int(round(float(v)*1000/res))
for m in re.finditer(r'\(net ("[^"]*"|\S+)(.*?)(?=\n\s*\(net |\Z)',t[t.index('(network_out'):],re.S):
    net=b.FindNet(m.group(1).strip('"')); assert net,m.group(1)
    for w in re.finditer(r'\(path (\S+) ([\d.]+)\s+([-\d.\s]+)\)',m.group(2)):
        q=[sc(v) for v in w.group(3).split()]; pts=list(zip(q[::2],q[1::2]))
        for a,c in zip(pts,pts[1:]):
            v=pcbnew.PCB_TRACK(b); v.SetStart(pcbnew.VECTOR2I(a[0],-a[1])); v.SetEnd(pcbnew.VECTOR2I(c[0],-c[1])); v.SetWidth(sc(w.group(2))); v.SetLayer(b.GetLayerID(w.group(1).strip('"'))); v.SetNet(net); b.Add(v); k+=1
    for w in re.finditer(r'\(via "?Via\[0-\d\]_(\d+):(\d+)_um"?\s+([-\d.]+) ([-\d.]+)',m.group(2)):
        x,y=sc(w.group(3)),-sc(w.group(4))
        if any(abs(x//1000-h[0])<3 and abs(y//1000-h[1])<3 for h in have): continue
        v=pcbnew.PCB_VIA(b); v.SetPosition(pcbnew.VECTOR2I(x,y)); v.SetWidth(int(w.group(1))*1000); v.SetDrill(int(w.group(2))*1000); v.SetNet(net); b.Add(v); k+=1
for t in b.GetTracks():
    for g,s_ in((t.GetStart,t.SetStart),(t.GetEnd,t.SetEnd)):
        p=g()
        if n=='avant': s_(pcbnew.VECTOR2I(min(90380000,max(9601000,p.x)),min(76380000,p.y)))
if '--stitch' in sys.argv:
    from pcbnew import VECTOR2I as V, FromMM as M
    bb=b.GetBoardEdgesBoundingBox(); cu=[l for l in b.GetEnabledLayers().CuStack()]
    ob=[]
    for f in b.GetFootprints():
        for q in f.Pads(): ob.append((q,[l for l in cu if q.IsOnLayer(l)] or cu, q.GetNetname()))
    for q in b.GetTracks(): ob.append((q,cu if q.GetClass()=='PCB_VIA' else [q.GetLayer()],q.GetNetname()))
    ob=[(q.GetEffectiveShape(l[0]),nm,q) for q,l,nm in ob]
    INS=[pcbnew.SHAPE_POLY_SET(z.Outline()) for z in b.Zones() if z.GetNetname()=='GND'][0]; INS.Inflate(-M(.35),16); put=[]; st=M(.8); x=bb.GetX()+M(1)
    KO=[z for z in b.Zones() if z.GetIsRuleArea()]+[z for z in b.Zones() if z.GetLayer()==pcbnew.F_Cu and z.GetNetname()!='GND' and not z.GetIsRuleArea()]
    while x<bb.GetRight()-M(.8):
        y=bb.GetY()+M(1)
        while y<bb.GetBottom()-M(.8):
            c=V(int(x),int(y)); ok=all(math.hypot(c.x-a.x,c.y-a.y)>M(1.9) for a in put)
            if ok and not INS.Contains(c): ok=False
            if ok:
                for sh,nm,q in ob:
                    if sh.Collide(c,M((.12 if q.GetClass()=="PAD" and not q.GetNetname() else 0)+.3+(.18 if nm!='GND' else .12))): ok=False;break
            if ok and any(z.Outline().Collide(c,M(.5)) for z in KO): ok=False
            if ok: put.append(c)
            y+=st
        x+=st
    for c in put:
        v=pcbnew.PCB_VIA(b); v.SetPosition(c); v.SetWidth(M(.6)); v.SetDrill(M(.3)); v.SetNet(b.FindNet('GND')); b.Add(v)
    print('vias de masse ajoutées',len(put))
nc=b.GetDesignSettings().m_NetSettings.m_DefaultNetClass; nc.SetClearance(pcbnew.FromMM(.15)); b.GetDesignSettings().m_MinResolvedSpokes=1; b.GetDesignSettings().m_MinThroughDrill=pcbnew.FromMM(.25); b.GetDesignSettings().m_CopperEdgeClearance=pcbnew.FromMM(.3)
pcbnew.ZONE_FILLER(b).Fill(b.Zones()); pcbnew.SaveBoard(n+'.kicad_pcb',b)
b=pcbnew.LoadBoard(n+'.kicad_pcb'); pcbnew.WriteDRCReport(b,n+'.drc.txt',pcbnew.EDA_UNITS_MILLIMETRES,True)
t=open(n+'.drc.txt').read(); print(k,'pistes/vias ;',collections.Counter(re.findall(r'^\[(\w+)\]',t,re.M)))
