import pcbnew,math
from pcbnew import VECTOR2I as V, FromMM as M
B='/usr/share/kicad/footprints/'
FP=dict(R='Resistor_SMD:R_0603_1608Metric',C='Capacitor_SMD:C_0603_1608Metric',C8='Capacitor_SMD:C_0805_2012Metric',CP='Capacitor_SMD:CP_Elec_6.3x7.7',F='Fuse:Fuse_1812_4532Metric',SO8='Package_SO:SOIC-8_3.9x4.9mm_P1.27mm',SMB='Diode_SMD:D_SMB',SMA='Diode_SMD:D_SMA',DZ='Diode_SMD:D_SOD-123',DFN='Package_DFN_QFN:AO_DFN-8-1EP_5.55x5.2mm_P1.27mm_EP4.12x4.6mm',S26='Package_TO_SOT_SMD:SOT-23-6',S23='Package_TO_SOT_SMD:SOT-23',S25='Package_TO_SOT_SMD:SOT-23-5')
J='Connector_JST:JST_'
def ph(n,h=0): return J+('PH_S%dB-PH-K_1x%02d_P2.00mm_Horizontal' if h else 'PH_B%dB-PH-K_1x%02d_P2.00mm_Vertical')%(n,n)
def sh(n): return J+'SH_BM%02dB-SRSS-TB_1x%02d-1MP_P1.00mm_Vertical'%(n,n)
class Bd:
    def __init__(s,name,layers=4):
        s.b=pcbnew.BOARD(); s.b.SetCopperLayerCount(layers); s.name=name; s.nets={}; s.parts=[]
        ds=s.b.GetDesignSettings(); ds.m_TrackMinWidth=M(.15); ds.m_ViasMinSize=M(.45); ds.m_MinClearance=M(.15); ds.m_CopperEdgeClearance=M(.3); ds.m_HoleToHoleMin=M(.25)
        ds.SetBoardThickness(M(1.6))
    def net(s,n):
        if n not in s.nets:
            i=pcbnew.NETINFO_ITEM(s.b,n); s.b.Add(i); s.nets[n]=i
        return s.nets[n]
    def load(s,fp):
        l,n=FP.get(fp,fp).split(':'); f=pcbnew.FootprintLoad(B+l+'.pretty',n); assert f,fp; f.SetFPID(pcbnew.LIB_ID(l,n)); return f
    def custom(s,name,pads,box=None,holes=(),texts=()):
        f=pcbnew.FOOTPRINT(s.b); f.SetFPID(pcbnew.LIB_ID('robot',name))
        for num,x,y,kind,a,b,d in pads:
            p=pcbnew.PAD(f); p.SetNumber(str(num))
            if kind=='t':
                p.SetAttribute(pcbnew.PAD_ATTRIB_PTH); p.SetLayerSet(p.PTHMask()); p.SetDrillSize(V(M(d),M(d))); p.SetShape(pcbnew.PAD_SHAPE_OVAL if a!=b else pcbnew.PAD_SHAPE_CIRCLE)
            else:
                p.SetAttribute(pcbnew.PAD_ATTRIB_SMD); p.SetLayerSet(p.SMDMask()); p.SetShape(pcbnew.PAD_SHAPE_RECT)
            p.SetSize(V(M(a),M(b))); p.SetPosition(V(M(x),M(y))); p.SetPos0(V(M(x),M(y))); f.Add(p)
        for x,y,d in holes:
            p=pcbnew.PAD(f); p.SetAttribute(pcbnew.PAD_ATTRIB_NPTH); p.SetLayerSet(p.UnplatedHoleMask()); p.SetShape(pcbnew.PAD_SHAPE_CIRCLE); p.SetSize(V(M(d),M(d))); p.SetDrillSize(V(M(d),M(d))); p.SetPosition(V(M(x),M(y))); p.SetPos0(V(M(x),M(y))); f.Add(p)
        if box:
            for lay,w,g in((pcbnew.F_SilkS,.15,0),(pcbnew.F_CrtYd,.05,0)):
                r=pcbnew.FP_SHAPE(f,pcbnew.SHAPE_T_RECT); r.SetStart(V(M(box[0]-g),M(box[1]-g))); r.SetEnd(V(M(box[2]+g),M(box[3]+g))); r.SetStart0(r.GetStart()); r.SetEnd0(r.GetEnd()); r.SetLayer(lay); r.SetWidth(M(w)); f.Add(r)
        return f
    def put(s,ref,f,val,xy,rot=0,side='F',nets=None,sym=None,desc=''):
        if isinstance(f,str): f=s.load(f)
        f.SetReference(ref); f.SetValue(val); s.b.Add(f)
        f.SetPosition(V(M(xy[0]),M(xy[1])))
        if side=='B': f.Flip(f.GetPosition(),True)
        f.SetOrientationDegrees(rot)
        f.Reference().SetTextSize(V(M(.8),M(.8))); f.Reference().SetTextThickness(M(.12)); f.Value().SetVisible(False)
        s.parts.append(dict(ref=ref,val=val,nets=dict(nets or {}),f=f,side=side,desc=desc))
        if nets:
            for p in f.Pads():
                n=nets.get(p.GetNumber())
                if n: p.SetNet(s.net(n))
        return f
    def centre(s,f,xy):
        "place le centre des pastilles électriques en xy"
        P=[p.GetPosition() for p in f.Pads() if p.GetNumber() not in('','MP')]
        x=(min(p.x for p in P)+max(p.x for p in P))/2;y=(min(p.y for p in P)+max(p.y for p in P))/2
        f.Move(V(int(M(xy[0])-x),int(M(xy[1])-y)))
    def outline(s,pts):
        for a,b in zip(pts,pts[1:]+pts[:1]):
            l=pcbnew.PCB_SHAPE(s.b,pcbnew.SHAPE_T_SEGMENT); l.SetStart(V(M(a[0]),M(a[1]))); l.SetEnd(V(M(b[0]),M(b[1]))); l.SetLayer(pcbnew.Edge_Cuts); l.SetWidth(M(.1)); s.b.Add(l)
    def zone(s,net,layer,pts,prio=0,clr=.2,solid=True,minw=.25):
        z=pcbnew.ZONE(s.b); z.SetLayer(layer); z.SetNet(s.net(net)); o=z.Outline(); o.NewOutline()
        for x,y in pts: o.Append(M(x),M(y))
        z.SetAssignedPriority(prio); z.SetLocalClearance(M(clr)); z.SetMinThickness(M(minw))
        z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL if solid else pcbnew.ZONE_CONNECTION_THERMAL); z.SetThermalReliefGap(M(.25)); z.SetThermalReliefSpokeWidth(M(.5)); s.b.Add(z); return z
    def text(s,t,xy,size=1,layer=pcbnew.F_SilkS,rot=0):
        x=pcbnew.PCB_TEXT(s.b); x.SetText(t); x.SetPosition(V(M(xy[0]),M(xy[1]))); x.SetTextSize(V(M(size),M(size))); x.SetTextThickness(M(size*.15)); x.SetLayer(layer); x.SetTextAngleDegrees(rot)
        if layer in(pcbnew.B_SilkS,): x.SetMirrored(True)
        s.b.Add(x)
    def tp(s,ref,net,xy,side='F'):
        f=pcbnew.FOOTPRINT(s.b); f.SetFPID(pcbnew.LIB_ID('robot','Point_de_mesure_1.5')); p=pcbnew.PAD(f); p.SetNumber('1'); p.SetAttribute(pcbnew.PAD_ATTRIB_SMD); ls=pcbnew.LSET(); ls.AddLayer(pcbnew.F_Cu); ls.AddLayer(pcbnew.F_Mask); p.SetLayerSet(ls); p.SetShape(pcbnew.PAD_SHAPE_CIRCLE); p.SetSize(V(M(1.5),M(1.5))); f.Add(p); f.SetAttributes(pcbnew.FP_EXCLUDE_FROM_BOM|pcbnew.FP_EXCLUDE_FROM_POS_FILES)
        s.put(ref,f,'mesure '+net,xy,0,side,nets={'1':net}); f.Reference().SetVisible(False); s.text(net,(xy[0],xy[1]-1.45),.8,pcbnew.F_SilkS if side=='F' else pcbnew.B_SilkS); return f
    def fill(s): pcbnew.ZONE_FILLER(s.b).Fill(s.b.Zones())
    def overlaps(s,ignore=()):
        "chevauchement des emprises, même face"
        out=[]
        def bb(f):
            f.BuildCourtyardCaches() if hasattr(f,'BuildCourtyardCaches') else None
            r=f.GetBoundingBox(False,False); return r
        P=s.parts
        for i,a in enumerate(P):
            for c in P[i+1:]:
                if a['side']==c['side']:
                    x,y=bb(a['f']),bb(c['f'])
                    ox=min(x.GetRight(),y.GetRight())-max(x.GetX(),y.GetX()); oy=min(x.GetBottom(),y.GetBottom())-max(x.GetY(),y.GetY())
                    if ox>M(.05) and oy>M(.05) and (a['ref'],c['ref']) not in ignore: out.append((a['ref'],c['ref'],round(ox/1e6,2),round(oy/1e6,2)))
        return out
