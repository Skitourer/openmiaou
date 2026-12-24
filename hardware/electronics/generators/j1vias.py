import pcbnew,math
from pcbnew import FromMM as M,VECTOR2I as V
import sys
b=pcbnew.LoadBoard('reglette.kicad_pcb'); net=b.FindNet('GND')
p=[q for q in b.FindFootprintByReference('J1').Pads() if q.GetNumber()=='6'][0]; print(p.GetPosition(),p.GetSize(),p.GetDrillSize())
vs=[t for t in b.GetTracks() if t.GetClass()=='PCB_VIA' and t.GetNetname()=='GND']; print([(t.GetPosition().x/1e6,t.GetPosition().y/1e6) for t in vs if math.hypot(t.GetPosition().x-p.GetPosition().x,t.GetPosition().y-p.GetPosition().y)<4e6])
ob=[q for f in b.GetFootprints() for q in f.Pads()]+list(b.GetTracks())
cu=list(b.GetEnabledLayers().CuStack()); z5=[z for z in b.Zones() if z.GetNetname() not in('GND',) and z.GetLayer()!=pcbnew.In2_Cu and not z.GetIsRuleArea()]
done=[]
cx,cy=p.GetPosition().x/1e6,p.GetPosition().y/1e6
C=sorted([(cx+.1*i,cy+.1*j) for i in range(-40,41) for j in range(-40,41)],key=lambda c:math.hypot(c[0]-cx,c[1]-cy))
for x,y in C:
    if len(done)>=8: break
    if y>72.7 or not (42.6<x<47.4) or y<66.6: continue
    c=V(M(x),M(y)); bad=False
    for q in ob:
        own=q.GetNetname()=='GND'; ispad=q.GetClass()=='PAD'
        sh=q.GetEffectiveShape((pcbnew.F_Cu if q.IsOnLayer(pcbnew.F_Cu) else pcbnew.B_Cu) if ispad else q.GetLayer())
        g=.3+(.02 if own and not (not ispad and q.GetClass()=='PCB_VIA') else .2)
        if own and q.GetClass()=='PCB_TRACK': continue
        if sh.Collide(c,M(g)): bad=True;break
    if bad or any(z.Outline().Collide(c,M(.5)) for z in z5) or any(math.hypot(x-a,y-d)<.75 for a,d in done): continue
    done.append((x,y)); v=pcbnew.PCB_VIA(b); v.SetPosition(c); v.SetWidth(M(.6)); v.SetDrill(M(.3)); v.SetNet(net); b.Add(v)
print(done)
pcbnew.ZONE_FILLER(b).Fill(b.Zones()); pcbnew.SaveBoard('reglette.kicad_pcb',b)
