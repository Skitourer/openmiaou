# pose des STL v10 : tout ce qui est au-dessus du servo de cou est remonté de 5 mm
import trimesh,numpy as np,os,re,sys
def T(o,z,x):
    z=np.array(z,float);x=np.array(x,float);y=np.cross(z,x);t=np.eye(4);t[:3,:3]=np.c_[x,y,z];t[:3,3]=o;return t
s,c=.905,.425
ER=T([44,6,253],[c,0,s],[s,0,-c])
TR={'servo_cou':T([0,0,141.5],[0,0,1],[0,1,0]),'servo_tete':T([0,0,216],[1,0,0],[0,0,-1]),'servo_oreille_d':ER,'oreille_d':ER,'insert_d':ER,'moyeu_d':ER,
'servo_oreille_g':T([-44,6,253],[-c,0,s],[s,0,c]),
'servo_patte_d':T([25,-32,90],[1,0,0],[0,1,0]),'servo_patte_g':T([-25,-32,90],[-1,0,0],[0,1,0]),'servo_queue':T([0,16,66.9],[1,0,0],[0,0,1]),
'servo_bascule':T([0,50,70],[0,1,0],[-1,0,0]),'moteur_fixe_d':T([59,0,60],[1,0,0],[0,1,0]),'moteur_d':T([59,0,60],[1,0,0],[0,1,0]),**{k:T([62,0,60],[1,0,0],[0,1,0]) for k in('roue_d','pneu_d','cabochon_d')},'patin':T([0,114,0],[0,0,1],[1,0,0])}
UP=re.compile('etagere|bride_cou|connecteur_cou|extension|collier|cou$|servo_cou|servo_tete|masque|crane|etrier|oeil|iris|reflet|truffe|chassis_face|camera|servo_oreille|oreille|insert|moyeu_[dgo]|toucher_tete|carte_tete|nappe_camera_|faisceau|fils_oeil|fils_oreille|fil_toucher|bus_servo_tete')
MIR=['joue','axe_hanche','moyeu','oreille','insert','moteur','moteur_fixe','patte','servo_patte','cable_roue','cable_dock','roue','pneu','cabochon','platine','fils_oeil','fils_oreille']
def up(n): return bool(UP.match(n))
def jobs(names):
    J=[(n,n,0) for n in names if n!='oreille_g']
    for a,b in [(m+'_d',m+'_g') for m in MIR]+[('contact_dock','contact_dock_g')]:
        if a in names: J=[j for j in J if j[1]!=b];J.append((a,b,True))
    return J
def load(src,a,m=0):
    t=trimesh.load(f'{src}/{a}.stl')
    if a in TR:t.apply_transform(TR[a])
    if up(a):t.apply_translation([0,0,5])
    if m is True:t.vertices=t.vertices*[-1,1,1];t.faces=t.faces[:,::-1]
    t.merge_vertices();return t
def all_(src,skip=None):
    names=[f[:-4] for f in sorted(os.listdir(src)) if f.endswith('.stl')]
    return {b:load(src,a,m) for a,b,m in jobs(names) if not(skip and re.match(skip,b))}
