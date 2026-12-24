import re,math,pcbnew,heapq,sys,numpy as np
from PIL import Image,ImageDraw
from pcbnew import FromMM as M, VECTOR2I as V
n=sys.argv[1]; b=pcbnew.LoadBoard(n+'.kicad_pcb'); bb=b.GetBoardEdgesBoundingBox(); X0,Y0=bb.GetX()/1e6,bb.GetY()/1e6
G=.05; W,H=int(bb.GetWidth()/1e6/G)+1,int(bb.GetHeight()/1e6/G)+1
LAY=[l for l in(pcbnew.F_Cu,)+(pcbnew.In2_Cu,pcbnew.B_Cu) if b.IsLayerEnabled(l)]; ALL=list(b.GetEnabledLayers().CuStack())
TW,CL,VR=.2,.18,.3
def poly2(img,ps,v=1):
    d=ImageDraw.Draw(img)
    for i in range(ps.OutlineCount()):
        o=ps.Outline(i); d.polygon([((o.CPoint(k).x/1e6-X0)/G,(o.CPoint(k).y/1e6-Y0)/G) for k in range(o.PointCount())],fill=v,outline=v)
def items():
    for f in b.GetFootprints():
        for p in f.Pads(): yield p
    for t in b.GetTracks(): yield t
_o={}
def OUT(g):
    g=round(g,2)
    if g not in _o:
        ps=pcbnew.SHAPE_POLY_SET(); b.GetBoardPolygonOutlines(ps); ps.Inflate(-M(g),16); im=Image.new('1',(W,H),0); poly2(im,ps); _o[g]=~np.array(im)
    return _o[g]
def block(net,grow,layers,zok=('GND',)):
    "cellules interdites au centre d'une piste/via"
    out=[]
    for l in layers:
        im=Image.new('1',(W,H),0)
        for it in items():
            if it.GetNetname()==net and not(hasattr(it,'GetAttribute') and it.GetAttribute()==pcbnew.PAD_ATTRIB_NPTH): continue
            if not it.IsOnLayer(l) and not (it.GetClass()=='PCB_VIA') and not(it.GetClass()=='PAD' and it.GetAttribute() in(pcbnew.PAD_ATTRIB_PTH,pcbnew.PAD_ATTRIB_NPTH)): continue
            if it.GetClass()=='PAD': ps=pcbnew.SHAPE_POLY_SET(); it.TransformShapeToPolygon(ps,l,M(grow+.03),M(.01)); poly2(im,ps)
            else:
                w=it.GetWidth()/2e6+grow+.03; d=ImageDraw.Draw(im); a,c=((it.GetPosition(),)*2 if it.GetClass()=='PCB_VIA' else (it.GetStart(),it.GetEnd()))
                a,c=[((q.x/1e6-X0)/G,(q.y/1e6-Y0)/G) for q in(a,c)]; r=w/G
                for q in(a,c): d.ellipse((q[0]-r,q[1]-r,q[0]+r,q[1]+r),fill=1)
                L=math.hypot(c[0]-a[0],c[1]-a[1])
                if L: nx,ny=-(c[1]-a[1])/L*r,(c[0]-a[0])/L*r; d.polygon([(a[0]+nx,a[1]+ny),(c[0]+nx,c[1]+ny),(c[0]-nx,c[1]-ny),(a[0]-nx,a[1]-ny)],fill=1)
        for z in b.Zones():
            if z.GetIsRuleArea() or(z.GetLayer()==l and z.GetNetname() not in(net,)+zok):
                ps=pcbnew.SHAPE_POLY_SET(z.Outline()); ps.Inflate(M(grow),16) if ps.OutlineCount() else None; poly2(im,ps)
        a=np.array(im); e=1; a[:e]=1;a[-e:]=1;a[:,:e]=1;a[:,-e:]=1; a|=OUT(grow+.31); out.append(a)
    return np.array(out)
def route(net,x,y,l0,goal=None,end=None):
    bt=block(net,CL+TW/2,LAY); bv=block(net,CL+VR,ALL,('GND','5V')).any(0)
    im=Image.fromarray(bv)
    for p in items():
        if p.GetClass()=='PAD' and p.GetNetname()==net and p.GetAttribute()==pcbnew.PAD_ATTRIB_SMD: ps=pcbnew.SHAPE_POLY_SET(); p.TransformShapeToPolygon(ps,p.GetLayer() if p.IsOnLayer(p.GetLayer()) else l0,M(VR+.03),M(.01)); poly2(im,ps)
    bv=np.array(im)
    sx,sy=int(round((x-X0)/G)),int(round((y-Y0)/G)); s=(LAY.index(l0),sy,sx); bt[s]=0
    if end: E=(LAY.index(end[2]),int(round((end[1]-Y0)/G)),int(round((end[0]-X0)/G))); bt[E]=0
    D={s:0}; prev={}; q=[(0,s)]; 
    while q:
        d,c=heapq.heappop(q)
        if d>D[c]: continue
        l,j,i=c
        if end and c==E:
            path=[c]
            while c in prev: c=prev[c]; path.append(c)
            return path[::-1]
        if not end and not bv[j,i] and (goal is None or goal[j,i]):
            path=[c]
            while c in prev: c=prev[c]; path.append(c)
            return path[::-1]
        for dj,di,w in((0,1,1),(0,-1,1),(1,0,1),(-1,0,1),(1,1,1.42),(1,-1,1.42),(-1,1,1.42),(-1,-1,1.42)):
            c2=(l,j+dj,i+di)
            if 0<=c2[1]<H and 0<=c2[2]<W and not bt[c2] and d+w<D.get(c2,1e9): D[c2]=d+w;prev[c2]=c;heapq.heappush(q,(d+w,c2))
        if not bv[j,i]:
            for l2 in range(len(LAY)):
                c2=(l2,j,i)
                if l2!=l and not bt[c2] and d+30<D.get(c2,1e9): D[c2]=d+30;prev[c2]=c;heapq.heappush(q,(d+30,c2))
def via(net,x,y):
    v=pcbnew.PCB_VIA(b);v.SetPosition(V(M(x),M(y)));v.SetWidth(M(2*VR));v.SetDrill(M(.3 if VR>.26 else .25));v.SetNet(b.FindNet(net));b.Add(v)
def lay(net,p,fin=True):
    P=[(LAY[l],X0+i*G,Y0+j*G) for l,j,i in p]; k=0
    while k<len(P)-1:
        a=P[k]
        if P[k+1][0]!=a[0]: via(net,a[1],a[2]); k+=1; continue
        m=k+1; dx,dy=P[m][1]-a[1],P[m][2]-a[2]
        while m+1<len(P) and P[m+1][0]==a[0] and abs(P[m+1][1]-P[m][1]-dx)<1e-6 and abs(P[m+1][2]-P[m][2]-dy)<1e-6: m+=1
        t=pcbnew.PCB_TRACK(b);t.SetStart(V(M(round(a[1],3)),M(round(a[2],3))));t.SetEnd(V(M(round(P[m][1],3)),M(round(P[m][2],3))));t.SetWidth(M(TW));t.SetLayer(a[0]);t.SetNet(b.FindNet(net));b.Add(t);k=m
    if fin: via(net,P[-1][1],P[-1][2])
def plane(net,l):
    im=Image.new('1',(W,H),0)
    for z in b.Zones():
        if z.GetNetname()==net and z.GetLayer()==l and not z.GetIsRuleArea():
            ps=pcbnew.SHAPE_POLY_SET(z.GetFilledPolysList(l)); ps.Inflate(-M(.35),16); poly2(im,ps)
    return np.array(im)
def pad(ref,num): 
    p=[q for q in b.FindFootprintByReference(ref).Pads() if q.GetNumber()==num][0]; return p
if __name__=='__main__':
    for a in sys.argv[2:]:
        if '>' in a:
            net,r1,r2=re.split('[:>]',a,maxsplit=2); f=lambda t:(lambda p:(p.GetPosition().x/1e6,p.GetPosition().y/1e6,pcbnew.F_Cu if p.IsOnLayer(pcbnew.F_Cu) else pcbnew.B_Cu))(pad(*t.split('.')))
            m=re.search(r'@([\d.]+)$',r2); TW=float(m[1]) if m else .2; r2=r2.split('@')[0]  # W_
            A,Z=f(r1),f(r2); r=route(net,*A,end=Z); print(a,r and len(r)*G)
            if r: lay(net,r,False)
            continue
        net,ref,num=a.split(':'); p=pad(ref,num); l=pcbnew.F_Cu if p.IsOnLayer(pcbnew.F_Cu) else pcbnew.B_Cu
        r=route(net,p.GetPosition().x/1e6,p.GetPosition().y/1e6,l,None if net=='GND' else plane(net,pcbnew.In2_Cu)); 
        if not r and net=='GND':
            VR,CL,TW=.25,.15,.15; r=route(net,p.GetPosition().x/1e6,p.GetPosition().y/1e6,l)
        print(a,'chemin',r and len(r)*G)
        if r: lay(net,r)
        VR,CL,TW=.3,.18,.2
    # îlots de masse sans via
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    skip=set()
    for it in range(16):
        todo=None
        for z in b.Zones():
            l=z.GetLayer()
            if z.GetIsRuleArea() or z.GetNetname()!='GND' or l not in(pcbnew.F_Cu,pcbnew.B_Cu): continue
            ps=z.GetFilledPolysList(l)
            for i in range(ps.OutlineCount()):
                o=ps.Outline(i); ins=lambda q:o.PointInside(q.GetPosition(),M(.6))
                if any(t.GetClass()=='PCB_VIA' and t.GetNetname()=='GND' and ins(t) for t in b.GetTracks()): continue
                P=[p for f in b.GetFootprints() for p in f.Pads() if p.GetNetname()=='GND' and p.IsOnLayer(l) and ins(p)]
                if any(p.GetAttribute()==pcbnew.PAD_ATTRIB_PTH for p in P): continue
                P=[p for p in P if (p.GetParent().GetReference(),p.GetNumber()) not in skip]
                if P: todo=(P,l); break
            if todo: break
        if not todo: break
        P,l=todo
        for p in P:
            r=route('GND',p.GetPosition().x/1e6,p.GetPosition().y/1e6,l)
            if r: break
        print('masse',p.GetParent().GetReference(),r and len(r)*G)
        if not r and VR>.26: VR,CL,TW=.25,.15,.15; continue
        if not r: skip.update((q.GetParent().GetReference(),q.GetNumber()) for q in P); VR,CL,TW=.3,.18,.2; continue
        lay('GND',r); skip.update((q.GetParent().GetReference(),q.GetNumber()) for q in P); VR,CL,TW=.3,.18,.2; pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    for t in list(b.GetTracks()):
        if t.GetClass()=='PCB_VIA' and any(p.GetAttribute()==pcbnew.PAD_ATTRIB_PTH and p.GetNetname()==t.GetNetname() and math.hypot(p.GetPosition().x-t.GetPosition().x,p.GetPosition().y-t.GetPosition().y)<7e5 for f in b.GetFootprints() for p in f.Pads()): b.Remove(t)
    b.GetDesignSettings().m_MinThroughDrill=M(.25)
    pcbnew.SaveBoard(n+'.kicad_pcb',b)
