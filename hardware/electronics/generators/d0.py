import pcbnew,sys
b=pcbnew.LoadBoard(sys.argv[1]); 
F=pcbnew.FromMM
tr=[t for t in b.GetTracks()]
for t in tr:
    for p in b.GetPads():
        if p.GetNetname()==t.GetNetname() or not p.IsOnLayer(t.GetLayer()): continue
        if t.GetEffectiveShape().Collide(p.GetEffectiveShape(t.GetLayer()),F(.15)): print(t.GetNetname(),t.GetLayerName(),'touche',pcbnew.Cast_to_FOOTPRINT(p.GetParent()).GetReference(),p.GetNumber(),p.GetNetname())
for f in b.GetFootprints():
    if f.GetReference() in('J1','U1','H1') : print(f.GetReference(),[(p.GetNumber(),p.GetNetname(),round(p.GetPosition().x/1e6-50,2),round(50-p.GetPosition().y/1e6,2)) for p in f.Pads()][:12])
    for p in f.Pads():
        if p.GetAttribute()==pcbnew.PAD_ATTRIB_NPTH: print('trou',f.GetReference(),round(p.GetPosition().x/1e6-50,2),round(50-p.GetPosition().y/1e6,2),p.GetDrillSize().x/1e6)
