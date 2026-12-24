import pcbnew,sys
b=pcbnew.LoadBoard(sys.argv[1]); M=pcbnew.FromMM; T=list(b.GetTracks()); f=lambda p:(round(p.x/1e6-50,1),round(50-p.y/1e6,1))
for i,p in enumerate(T):
    for q in T[i+1:]:
        if p.GetNetname()!=q.GetNetname() and (p.IsOnLayer(q.GetLayer()) or q.IsOnLayer(p.GetLayer())or 'VIA' in p.GetClass()+q.GetClass()) and p.GetEffectiveShape().Collide(q.GetEffectiveShape(),M(.15)): print(p.GetNetname(),q.GetNetname(),f(p.GetStart()),f(q.GetStart()))
