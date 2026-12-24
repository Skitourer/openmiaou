import pcbnew,sys,re,subprocess
from pcbnew import FromMM as M
n=sys.argv[1]; POW=set(sys.argv[2].split(',')); PLN=sys.argv[3].split(',') if len(sys.argv)>3 else []; passes=sys.argv[4] if len(sys.argv)>4 else '60'
b=pcbnew.LoadBoard(n+'0.kicad_pcb')
kill=[]
for z in b.Zones():
    if z.GetLayer() in(pcbnew.F_Cu,pcbnew.B_Cu,pcbnew.In2_Cu):
        nm=z.GetNetname()
        if z.GetLayer()==pcbnew.In2_Cu and nm!='GND': continue
        if nm in('GND','5V'): kill.append(z)
        else: z.SetIsRuleArea(True); z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(False); z.SetDoNotAllowPads(False); z.SetDoNotAllowCopperPour(False); z.SetDoNotAllowFootprints(False)
for z in kill: b.Remove(z)
pcbnew.SaveBoard(n+'_r.kicad_pcb',b); b=pcbnew.LoadBoard(n+'_r.kicad_pcb')
fine=n=='charge'
if fine:
    nc=b.GetDesignSettings().m_NetSettings.m_DefaultNetClass; nc.SetViaDiameter(M(.45)); nc.SetViaDrill(M(.25)); pcbnew.SaveBoard(n+'_r.kicad_pcb',b)
assert pcbnew.ExportSpecctraDSN(b,n+'.dsn')
t=open(n+'.dsn').read()
i=t.index('(class kicad_default'); d=0
for j in range(i,len(t)):
    d+=(t[j]=='(')-(t[j]==')')
    if d==0: break
c=t[i:j+1]; names=re.findall(r'"[^"]*"|\S+',c[len('(class kicad_default'):c.index('(circuit')])
nets=[x for x in names if x.strip('"')]
pw=[x for x in nets if x.strip('"') in POW]; sg=[x for x in nets if x not in pw]
via=re.search(r'\(use_via ([^)]*)\)',c).group(1)
cl=lambda nm,ns,w,cr:f'(class {nm} {" ".join(ns)}\n (circuit (use_via {via}))\n (rule (width {w}) (clearance {cr})))\n'
t=t[:i]+cl('sig',sg,*((150,151) if fine else (200,170)))+cl('pow',pw,700,200)+t[j+1:]
for l in PLN: t=re.sub(r'(\(layer '+re.escape(l)+r'\s*\(type )signal',r'\1power',t)
open(n+'.dsn','w').write(t)
