cp reglette_a.kicad_pcb reglette.kicad_pcb; python3 - 2>/dev/null <<'E'
import pcbnew
from pcbnew import FromMM as M, VECTOR2I as V
b=pcbnew.LoadBoard('reglette.kicad_pcb')
for t in b.GetTracks():
    if t.GetClass()!='PCB_VIA':
        for g,s in((t.GetStart,t.SetStart),(t.GetEnd,t.SetEnd)):
            p=g()
            if p.y>M(72.99): s(V(p.x,M(72.99)))
            elif p.x<M(71.5) and M(64.3)<p.y<M(64.83): s(V(p.x,M(64.83)))
for t in b.GetTracks():
    if t.GetClass()=='PCB_VIA' and t.GetPosition().y>M(72.78): t.SetPosition(V(t.GetPosition().x,M(72.78)))
for t in b.GetTracks():
    p=t.GetPosition()
    if t.GetClass()=='PCB_VIA' and p.x<M(72) and p.y<M(65.02): t.SetPosition(V(p.x,M(65.02)))
pcbnew.SaveBoard('reglette.kicad_pcb',b)
E
python3 fin.py reglette GND:J3:25 2>&1 | grep -v swig; python3 p5.py 2>&1|grep -v swig; python3 fin.py reglette 5V:C2:1 5V:C1:1 5V:J4:1 5V:F2:2 5V:F1:2 5V:J2:1 2>&1 | grep -v swig;  python3 drc.py reglette | tail -1
python3 - 2>/dev/null <<'P'
import pcbnew
from pcbnew import FromMM as M, VECTOR2I as V
b=pcbnew.LoadBoard('reglette.kicad_pcb')
for t in b.GetTracks():
    p=t.GetPosition()
    for (x,y),(u,v) in {(70.35,66.75):(70.42,66.70),(52.25,66.15):(52.14,66.13)}.items():
        if t.GetClass()=='PCB_VIA' and abs(p.x-M(x))<2000 and abs(p.y-M(y))<2000: t.SetPosition(V(M(u),M(v)))
pcbnew.ZONE_FILLER(b).Fill(b.Zones()); pcbnew.SaveBoard('reglette.kicad_pcb',b)
P
python3 drc.py reglette | tail -1
python3 j2vias.py; python3 j1vias.py; python3 drc.py reglette | tail -1
