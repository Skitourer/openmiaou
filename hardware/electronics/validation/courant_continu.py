# Résolution du courant continu dans le cuivre d'un réseau (grille 0,1 mm, toutes couches, vias)
import sys,pcbnew,numpy as np,math
from PIL import Image,ImageDraw
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
G=.1; RHO=1.72e-8*1.2   # cuivre à ~70 °C
T=dict(ext=35e-6,int=35e-6)
def solve(board,net,src,sinks,tint=35e-6):
    b=pcbnew.LoadBoard(board); bb=b.GetBoardEdgesBoundingBox(); X0,Y0=bb.GetX()/1e6,bb.GetY()/1e6; W,H=int(bb.GetWidth()/1e6/G)+2,int(bb.GetHeight()/1e6/G)+2
    L=list(b.GetEnabledLayers().CuStack()); n=len(L); M=np.zeros((n,H,W),bool); pads={}
    px=lambda p:((p.x/1e6-X0)/G,(p.y/1e6-Y0)/G)
    def poly(im,ps):
        d=ImageDraw.Draw(im)
        for i in range(ps.OutlineCount()):
            d.polygon([px(ps.Outline(i).CPoint(k)) for k in range(ps.Outline(i).PointCount())],fill=1)
            for h in range(ps.HoleCount(i)): d.polygon([px(ps.Hole(i,h).CPoint(k)) for k in range(ps.Hole(i,h).PointCount())],fill=0)
    links=[]
    for li,l in enumerate(L):
        im=Image.new('1',(W,H),0)
        for z in b.Zones():
            if not z.GetIsRuleArea() and z.GetNetname()==net and z.IsOnLayer(l): 
                t=Image.new('1',(W,H),0); poly(t,z.GetFilledPolysList(l)); im=Image.fromarray(np.array(im)|np.array(t))
        d=ImageDraw.Draw(im)
        for t in b.GetTracks():
            if t.GetNetname()!=net: continue
            r=t.GetWidth()/2e6/G
            if t.GetClass()=='PCB_VIA': c=px(t.GetPosition()); d.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),fill=1)
            elif t.GetLayer()==l:
                a,c=px(t.GetStart()),px(t.GetEnd()); d.line((a,c),fill=1,width=max(1,int(round(2*r)))); [d.ellipse((q[0]-r,q[1]-r,q[0]+r,q[1]+r),fill=1) for q in(a,c)]
        for f in b.GetFootprints():
            for p in f.Pads():
                if p.GetNetname()==net and p.IsOnLayer(l):
                    ps=pcbnew.SHAPE_POLY_SET(); p.TransformShapeToPolygon(ps,l,0,10000); t=Image.new('1',(W,H),0); poly(t,ps); a=np.array(t); im=Image.fromarray(np.array(im)|a); d=ImageDraw.Draw(im)
                    pads.setdefault(f.GetReference()+'.'+p.GetNumber(),[]).append((li,a))
        M[li]=np.array(im)
    idx=-np.ones(M.shape,int); idx[M]=np.arange(M.sum()); N=M.sum(); I=[];J=[];V=[]
    def add(i,j,g): I.extend([i,j,i,j]);J.extend([j,i,i,j]);V.extend([-g,-g,g,g])
    E=[]
    for li in range(n):
        th=35e-6 if li in(0,n-1) else tint; g=th/RHO
        for ax in(1,0):
            a=idx[li][:,:-1] if ax else idx[li][:-1]; c=idx[li][:,1:] if ax else idx[li][1:]; m=(a>=0)&(c>=0); a,c=a[m],c[m]; gg=np.full(len(a),g)
            I+=[a,c,a,c];J+=[c,a,a,c];V+=[-gg,-gg,gg,gg]
    I=[np.concatenate(I)];J=[np.concatenate(J)];V=[np.concatenate(V)]
    vias=[]
    def barrel(c,dr,thk=1.55e-3,plate=20e-6):
        x,y=int(round(c[0])),int(round(c[1])); prev=None
        ids=[]
        for li in range(n):
            # anneau de cellules autour du trou
            k=idx[li][max(0,y-1):y+2,max(0,x-1):x+2]; k=k[k>=0]
            if len(k): ids.append((li,k))
        for (l1,k1),(l2,k2) in zip(ids,ids[1:]):
            R=RHO*thk*(l2-l1)/(n-1)/(math.pi*dr*1e-3*plate); g=1/R
            m=min(len(k1),len(k2)); 
            for a,c in zip(k1[:m],k2[:m]): vias.append((a,c,g/m,c0(c_=c) if 0 else (x,y),l1,l2,dr))
    c0=None
    for t in b.GetTracks():
        if t.GetNetname()==net and t.GetClass()=='PCB_VIA': barrel(px(t.GetPosition()),t.GetDrill()/1e6)
    for f in b.GetFootprints():
        for p in f.Pads():
            if p.GetNetname()==net and p.GetAttribute()==pcbnew.PAD_ATTRIB_PTH: barrel(px(p.GetPosition()),p.GetDrillSize().x/1e6)
    if vias:
        a=np.array([v[0] for v in vias]);c=np.array([v[1] for v in vias]);g=np.array([v[2] for v in vias]); I+=[a,c,a,c];J+=[c,a,a,c];V+=[-g,-g,g,g]
    rhs=np.zeros(N); 
    def cells(ref):
        r=[]; 
        for li,a in pads[ref]: k=idx[li][a]; r.append(k[k>=0])
        return np.concatenate(r)
    # source : pastilles à 0 V (forte conductance)
    big=1e6
    s=np.concatenate([cells(r) for r in src]); s=np.unique(s); I.append(s);J.append(s);V.append(np.full(len(s),big/len(s)))
    for refs,cur in sinks:
        k=np.unique(np.concatenate([cells(r) for r in refs])); rhs[k]+=cur/len(k)
    I,J,V=map(np.concatenate,(I,J,V)); A=coo_matrix((V,(I,J)),shape=(N,N)).tocsr()
    A=A+coo_matrix((np.full(N,1e-9),(range(N),range(N))),shape=(N,N)).tocsr()
    u=spsolve(A,rhs)
    out={}
    U=np.full(M.shape,np.nan); U[M]=u; best=(0,)
    for li in range(n):
        th=35e-6 if li in(0,n-1) else tint
        jx=np.zeros((H,W));jy=np.zeros((H,W)); dx=np.nan_to_num(U[li][:,1:]-U[li][:,:-1]);dy=np.nan_to_num(U[li][1:]-U[li][:-1])
        jx[:,:-1]=dx/RHO*th/ (G)   # A par mm de largeur
        jy[:-1]=dy/RHO*th/ (G)
        j=np.hypot(jx,jy)
        # moyenne sur 0,5 mm pour ignorer les pointes d'angle
        from scipy.ndimage import uniform_filter
        jm=uniform_filter(j,5); k=np.unravel_index(jm.argmax(),jm.shape)
        out[L[li]]=(round(jm[k],2),round(k[1]*G,1),round(k[0]*G,1))
    vi={}
    for a,c,g,xy,l1,l2,dr in vias: vi[(xy,l1)]=vi.get((xy,l1),0)+abs(u[a]-u[c])*g
    top=sorted(((round(v,2),xy) for (xy,l),v in vi.items()),reverse=True)[:3]
    drops={refs[0]:round(max(u[cells(refs[0])])*1e3,1) for refs,_ in sinks}; P=sum((u[k]*rhs[k]) for k in np.nonzero(rhs)[0])
    print(board.split('/')[-1],net,'chute mV',drops,'| pertes W',round(P,3),'| A/mm max',{b.GetLayerName(k):v for k,v in out.items()},'| via max A',top,flush=True)
S=sys.argv.pop(1).rstrip('/')+'/'  # dossier des .kicad_pcb, puis noms des cas
C={
'a1':(S+'avant.kicad_pcb','VBAT',['J1.2'],[(['Q1.5'],8),(['H1.6'],1)]),
'a2':(S+'avant.kicad_pcb','VCOM',['Q1.1','Q1.2','Q1.3'],[(['Q2.1','Q2.2','Q2.3'],8)]),
'a3':(S+'avant.kicad_pcb','V_SW',['Q2.5'],[(['Q3.1','Q3.2','Q3.3'],6),(['H1.5','H1.7'],2.5)]),
'a4':(S+'avant.kicad_pcb','V_MOT',['Q3.5'],[(['Q7.5'],3),(['F1.1'],1.5),(['F2.1'],1.5),(['F3.1'],1.5)]),
'a5':(S+'avant.kicad_pcb','VC',['Q7.1','Q7.2','Q7.3'],[(['Q10.1','Q10.2','Q10.3'],3)]),
'a6':(S+'avant.kicad_pcb','V_RM',['Q10.5'],[(['F4.1'],1.5),(['F5.1'],1.5)]),
'a7':(S+'avant.kicad_pcb','GND',['J1.1'],[(['H1.4','H1.8','H1.17'],3.5),(['J2.1'],1.5),(['J3.1'],1.5),(['J4.1'],1.5),(['J6.3'],1.5),(['J7.3'],1.5)]),
'a8':(S+'avant.kicad_pcb','V_M1',['F4.2'],[(['J6.4'],1.5)]),
'a9':(S+'avant.kicad_pcb','V_M2',['F5.2'],[(['J7.4'],1.5)]),
'a10':(S+'avant.kicad_pcb','V_QUEUE',['F1.2'],[(['J2.2'],1.5)]),
'a11':(S+'avant.kicad_pcb','V_COU',['F2.2'],[(['J3.2'],1.5)]),
'a12':(S+'avant.kicad_pcb','V_PATTES',['F3.2'],[(['J4.2'],1.5)]),
'a13':(S+'avant.kicad_pcb','VUSB',['J9.1'],[(['H1.16'],1)]),
'a14':(S+'avant.kicad_pcb','VDOCK',['J9.2'],[(['H1.15'],1)]),
'r1':(S+'reglette.kicad_pcb','5V',['J1.8','J1.9','J1.10'],[(['J3.2','J3.4'],3),(['F1.2'],1.5),(['J4.1'],.6),(['F2.2'],.2)]),
'r2':(S+'reglette.kicad_pcb','GND',['J1.5','J1.6','J1.7','J1.1'],[(['J3.6','J3.9','J3.14','J3.20','J3.25','J3.30','J3.34','J3.39'],3),(['J2.2'],1.5),(['J4.2'],.6),(['Q1.2'],.2)]),
'r3':(S+'reglette.kicad_pcb','5V_T',['F1.1'],[(['J2.1'],1.5)]),
't1':(S+'tete.kicad_pcb','5V',['J5.1'],[(['J3.2'],.6),(['J4.2'],.6),(['D1.2'],.4)]),
't2':(S+'tete.kicad_pcb','GND',['J5.2'],[(['J3.3'],.6),(['J4.3'],.6),(['U1.GND'],.4)]),
'b1':(S+'arriere.kicad_pcb','V_SW',['H1.5','H1.7'],[(['U1.2'],2.5)]),
'b2':(S+'arriere.kicad_pcb','5V',['U1.5'],[(['Q11.1','Q11.2','Q11.3'],5)]),
'b3':(S+'arriere.kicad_pcb','5V_PI',['Q11.5'],[(['J1.8','J1.9','J1.10'],5)]),
'b4':(S+'arriere.kicad_pcb','GND',['H1.4','H1.8','H1.17'],[(['J1.1','J1.5','J1.6','J1.7'],5)]),
'b5':(S+'arriere.kicad_pcb','VBAT',['H1.6'],[(['F7.1'],1)]),
'b6':(S+'arriere.kicad_pcb','VBAT_CH',['F7.2'],[(['J2.6'],1)]),
'b7':(S+'arriere.kicad_pcb','VUSB',['H1.16'],[(['J2.1'],1)]),
'c1':(S+'charge.kicad_pcb','VUSB',['J1.1'],[(['Q1.3'],1)]),
'c2':(S+'charge.kicad_pcb','VDOCK',['J1.2'],[(['Q3.3'],1)]),
'c3':(S+'charge.kicad_pcb','VBUS',['Q4.3'],[(['U1.2','U1.3'],1)]),
'c4':(S+'charge.kicad_pcb','VBAT',['U1.22','U1.23'],[(['J1.6'],1)]),
'c5':(S+'charge.kicad_pcb','SW1',['U1.28'],[(['L1.1'],1.5)]),
'c6':(S+'charge.kicad_pcb','GND',['U1.27'],[(['J1.3','J1.4'],1.5)]),
}
if __name__=='__main__':
    for k in sys.argv[1:]:
        try: solve(*C[k],tint=17.5e-6)
        except Exception as e: print(k,'ERR',repr(e)[:200])
