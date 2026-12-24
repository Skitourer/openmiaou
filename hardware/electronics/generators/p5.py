import pcbnew
from pcbnew import FromMM as M, VECTOR2I as V
b=pcbnew.LoadBoard('reglette.kicad_pcb'); net=b.FindNet('5V'); X=lambda x,y:V(M(x+50),M(50-y))
def zone(l,pts,pr):
    z=pcbnew.ZONE(b); z.SetLayer(l); z.SetNet(net); o=z.Outline(); o.NewOutline(); [o.Append(X(*p)) for p in pts]; z.SetAssignedPriority(pr); z.SetLocalClearance(M(.2)); z.SetMinThickness(M(.25)); z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL); b.Add(z)
zone(pcbnew.F_Cu,[(-2.2,-22.9),(3.9,-22.9),(3.9,-15.0),(-2.2,-15.0)],3)
zone(pcbnew.B_Cu,[(30.9,-23),(37.8,-23),(37.8,-18.4),(30.9,-18.4)],3)
zone(pcbnew.F_Cu,[(30.9,-23),(40.4,-23),(40.4,-18.4),(30.9,-18.4)],3)
q=[p for p in b.FindFootprintByReference('F1').Pads() if p.GetNetname()=='5V'][0].GetPosition(); fx,fy=q.x/1e6-50,50-q.y/1e6
zone(pcbnew.F_Cu,[(fx-3.2,fy-.75),(fx+1.8,fy-.75),(fx+1.8,fy+1.7),(fx-3.2,fy+1.7)],3)
ob=[]
for f in b.GetFootprints(): ob+=list(f.Pads())
ob+=list(b.GetTracks())
C=[(-2.2+.08*i,-22.8+.1*j) for j in range(78) for i in range(80)]+[(x,y) for x in(32.86,35.6,36.7) for y in(-18.9,-20.0,-21.2,-22.4)]+[(fx-3+.1*i,fy-.5+.1*j) for j in range(20) for i in range(46)]+[(31.6,-19),(34.1,-19)]
done=[];k={'g':0,'d':0}
for x,y in C:
    c=X(x,y); bad=False
    for q in ob:
        own=q.GetNetname()=='5V'
        if q.GetEffectiveShape(q.GetLayer() if q.GetClass()!='PAD' else (pcbnew.F_Cu if q.IsOnLayer(pcbnew.F_Cu) else pcbnew.B_Cu)).Collide(c,M(.3+(.0 if own else .17))): bad=True;break
    if not bad and any(abs(x-a)<.75 and abs(y-d)<.66 for a,d in done): bad=True
    if bad: continue
    done.append((x,y))
    v=pcbnew.PCB_VIA(b); v.SetPosition(c); v.SetWidth(M(.6)); v.SetDrill(M(.3)); v.SetNet(net); b.Add(v); ob.append(v); k['g' if x<10 else 'd']+=1
print('vias 5 V : prise',k['g'],'broches du Pi',k['d'])
pcbnew.ZONE_FILLER(b).Fill(b.Zones()); pcbnew.SaveBoard('reglette.kicad_pcb',b)
