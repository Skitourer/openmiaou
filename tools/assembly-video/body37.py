import sys;sys.path.insert(0,'build/f35')
from lib35 import *;import lib35;import numpy as np,math
FI=math.radians(34);PS=(16+16*math.sin(FI),66.9+16*math.cos(FI));PH=(50+16*math.sin(FI),70+16*math.cos(FI))
A=np.array;Z=[0,0,1];D=[0,0,-1];B=[0,1,0];AV=[0,-1,0];F=Film();up=lambda h=85:[[0,0,h],[0,0,0]];dn=lambda h=85:[[0,0,-h],[0,0,0]]
fr=lambda h=85:[[0,-h,0],[0,0,0]];bk=lambda h=85:[[0,h,0],[0,0,0]]
seam=A([0,.7315,.6818]);yv=A([0,.6818,-.7315])
R=(180,0,0);SIDE=(0,90,0);BACK=(-90,0,0)
ST=[f'entretoise_{i}' for i in(1,2,3,4)]
tete='etrier servo_oreille_d servo_oreille_g carte_tete chassis_face camera oeil_d oeil_g iris_d iris_g reflet_d reflet_g fils_oeil_d fils_oeil_g fils_oreille_d fils_oreille_g'.split()
haut_t='masque truffe crane toucher_tete fil_toucher oreille_d oreille_g insert_d insert_g moyeu_d moyeu_g'.split()
allp=tete+haut_t+['ventilateur','conduit','axe_hanche_d','axe_hanche_g','moyeu_queue','platine_boutons','interrupteur','poussoir','cou','servo_cou','etagere','bas','haut','trappe','porte_prises','contact_dock','contact_dock_c','contact_dock_g','usb_c','capteur_distance','collier','hanche','queue','bout','patin']+[a+b for a in('joue','patte','moteur','moteur_fixe','roue','pneu','cabochon') for b in('_d','_g')]
F.module(allp)
s=F.step('Monter le corps du robot chat','Outils : fer à souder, tournevis six pans 2,5, 2 et 1,5 mm, colliers de serrage.',([0,10,150],-35,14,620),new=False,kick='FILM DE MONTAGE',notool=1);s.cam([0,10,150],35,14,600,h=5,t=5.6);s.t=5.6;s.end(.2)
# 1
F.module(['cadre'])
s=F.step('Poser les inserts du cadre','6 inserts M3 sous le cadre : ils recevront les vis des coques et de la trappe.',([0,0,40],25,36,260),pose=R)
i1=s.scr([((x,y,31.3),D) for x,y in((16,33.5),(16,-33.5),(0,-33.5),(-16,-33.5),(-16,33.5),(0,33.5))],'M3',5,'iron',[25,25,5,-25,-25,-5],32,235,kind='insert',first=2.4,nxt=1.25,far=45,off=25);s.end(.4)
# 2
F.module(['squelette'])
s=F.step('Inserts et écrous des moteurs','Un insert M3 de chaque côté du châssis, et un écrou M3 glissé par le dessus dans sa fente.',([50,6,95],60,24,260),new=False)
ip=s.scr([((50,13.4,99),[1,0,0])],'M3',5,'iron',55,20,230,kind='insert',first=2.4,far=45,off=25);s.mark((48.3,-7,109),'Fente de l\'écrou',dur=1.8).wait(1.2)
ip+=s.scr([((-50,13.4,99),[-1,0,0])],'M3',5,'iron',-55,20,230,kind='insert',first=2.4,far=45,off=25);s.end(.4)
s=F.step('Inserts de la hanche et des boutons','2 inserts M3 dans chaque palier de hanche, 2 derrière pour la platine des boutons, 1 à gauche pour la carte de charge.',([0,45,90],115,24,300),new=False)
ip+=s.scr([((46*q,50,z),[q,0,0]) for q in(1,-1) for z in(76.6,63.4)],'M3',5,'iron',[60,60,120,120],20,240,kind='insert',first=2.4,nxt=1.3,far=45,off=25,raw=0)
ip+=s.scr([((13.7*q,41.5,106.2),B) for q in(-1,1)],'M3',5,'iron',[165,195],22,240,kind='insert',first=2.0,nxt=1.3,far=45,off=25);ip+=s.scr([(N((-51,21.5,115.6)),Z)],'M3',5,'iron',-70,34,230,kind='insert',first=2.0,far=45,off=25);s.end(.4)
F.module(ST)
s=F.step('Fixer les entretoises au châssis','4 vis M3 x 8 à tête fraisée, noyées dans le châssis : les servos de pattes viendront plaquer dessus. Chaque entretoise de 45 mm est faite d\'une 30 et d\'une 15 vissées au frein-filet.',([0,0,95],35,32,380),pose=R).move(['squelette'],dn(),1.8,screws=ip)
a2=s.scr([((x,y,102.9),D) for x,y in((25,-28.5),(21,37),(-21,37),(-25,-28.5))],'M3',8,'h25',[20,165,-165,-20],48,250,off=34);s.end()
# 4
s=F.step('Poser les servos de pattes','Les vis noyées ne gênent pas : le servo plaque à plat. Axes vers les roues, une butée au centre les empêche de se rapprocher.',([0,-15,85],25,38,340),pose=R).move(['servo_patte_d'],dn(),1.5).move(['servo_patte_g'],dn(),1.5).mark((45,-32,90),'Axe vers la roue',dur=1.8).wait(1);s.end()
s=F.step('Serrer les brides','2 vis à tête fraisée par bride. Tout de suite après, brancher leur câble : il fait le tour des deux servos, bout libre vers l\'avant.',([0,-15,80],25,38,320),pose=R,new=False).move(['bride_servo_d'],dn(60),1.2).move(['bride_servo_g'],dn(60),1.2)
a4=s.scr([((x,y,75),D) for x,y in((31,6.5),(26,-45.9),(-26,-45.9),(-31,6.5))],'M3',10,'h25',[60,25,-25,-60],36,215);s.cam([0,-22,85],20,40,230,t=s.t+.3);s.t+=.5;s.move(['cable_pattes'],fr(45),1.4).mark(N((4,-46,83)),'Câble des pattes',dur=1.8).wait(1.6);s.end()
# 3
kq=list(F.placed);sqq=list(F.scr)
F.module(['manivelle'])
s=F.step('Visser la manivelle sur le servo','Sur la table : un insert M3 au bout du bras. Servo au centre, bras incliné vers l\'arrière, puis 4 vis dans le palonnier.',([22,20,72],60,24,190))
im=s.scr([((28,*PS),[1,0,0])],'M3',5,'iron',60,24,180,kind='insert',first=2.2,far=45,off=25);s.move(['servo_queue'],[[-70,0,0],[0,0,0]],1.4)
im+=s.scr([((23.5,16+4.95*a,66.9+4.95*b),[1,0,0]) for a,b in((1,1),(1,-1),(-1,-1),(-1,1))],'M3',6,'h25',60,20,200,first=2.2,nxt=1.3);s.end()
F.module(kq,sqq)
s=F.step('Glisser le servo de queue','Entre ses deux joues, manivelle à droite du chat. 2 vis M2 par la gauche, à travers les trous du flanc. Puis brancher son câble, bout libre vers l\'avant.',([0,10,85],150,34,340),pose=R).move(['servo_queue','manivelle'],dn(),1.8,screws=im).mark((25,*PS),'Manivelle à droite',dur=2).wait(1)
a3=s.scr([((-17.7,y,99.7),[-1,0,0]) for y in(26.25,5.75)],'M2',6,'h15',[-125,-120],24,270,off=48,far=70);s.cam([-15,5,78],-70,26,270,t=s.t+.4);s.t+=.6;g_=s.t;s.move(['cable_queue'],[[-45,0,-10],[0,0,0]],1.4).mark((-22,12,80),'Prise du servo',dur=1.8).wait(1.6);s.ghost(['squelette'],g_-.3,s.t);s.end()
# 5
s=F.step('Visser le cadre de batterie','Batterie absente. 2 vis de chaque côté, avant les moteurs qui les cachent.',([0,0,60],35,30,340),pose=R).move(['cadre'],dn(70),1.6,screws=i1)
a5=s.scr([((41.8*q,y,62.5),[q,0,0]) for q,y in((1,24),(1,17.8),(-1,17.8),(-1,24))],'M3',8,'h25',[125,120,-120,-125],24,235,off=34);s.end()
# 10
kc=list(F.placed);sc=list(F.scr)
F.module(['carte'])
s=F.step('Brancher deux câbles sur la carte','Sur la table, avant de poser la carte : celui du Pi (10 points) et celui de la carte de charge (6 points). Ces prises seront cachées ensuite.',([0,-15,75],35,34,230),hand='À la main').wait(.5).move(['cable_pi'],up(45),1.5).mark((-3.3,-11,74),'Câble du Pi',dur=1.7).wait(1.2).move(['cable_module'],up(45),1.4).mark((-15.5,-3,74),'Câble de la carte de charge',dur=1.8).wait(1.4);s.end()
F.module(kc,sc)
s=F.step('Glisser et visser la carte maison','Sa partie arrière coulisse dans les rainures du cadre, au-dessus de la batterie. Vis à deux hauteurs : un seul sens possible.',([0,-35,65],25,14,300)).move(['carte','cable_pi','cable_module'],fr(),1.9).mark(N((29.4,-34,79)),'Vis haute',dur=1.7).mark(N((-29.4,-34,73.5)),'Vis basse',dur=1.7)
a10=s.scr([((29.4,-32.6,69),AV),((-29.4,-32.6,63.5),AV)],'M2,5',8,'h20',[38,-38],16,230,off=34);s.end()
s=F.step('Brancher les servos et le fil de batterie','Pattes, queue, puis la sonde et le fil de batterie. La prise libre reste vide, avec un capuchon isolant : la batterie vient en tout dernier.',([0,-35,72],20,20,240),new=False,hand='À la main').mark(N((4,-46,82)),'Pattes',dur=1.7).wait(1.7).mark(N((-20.5,-47,82)),'Queue',dur=1.7).wait(1.7)
s.move(['cable_sonde'],fr(45),1.2).mark(N((26,-43,61)),'Sonde de batterie',dur=1.6).wait(1.2).move(['cable_batterie'],fr(45),1.4).mark(N((-35,-52,72)),'Batterie : bout libre vide',dur=2.2).wait(1.8);s.end()
# hanche
kh=list(F.placed);sh_=list(F.scr)
F.module(['biellette'])
s=F.step('Relier la biellette à la hanche','Un insert M3 côté gauche. Le tourillon entre dans le flanc droit de la hanche ; rondelle large et vis M3 à tête bombée, noyées.',([30,45,80],55,20,240))
ih=s.scr([((28.1,*PH),[-1,0,0])],'M3',5,'iron',-55,20,190,kind='insert',first=2.2,far=45,off=25);s.cam([30,45,80],55,20,260,t=s.t+.5);s.t+=.5
s.move(['hanche'],[[85,0,0],[0,0,0]],1.6).move(['rondelle_biellette'],[[45,0,0],[0,0,0]],1.0)
ih+=s.scr([((37.4,*PH),[1,0,0])],'M3',8,'h20',55,18,210,label='M3 x 8 tête bombée',first=2.2);s.end()
s=F.step('Monter le servo de bascule','Une butée à droite : il n\'entre que dans un sens. 3 vis par l\'arrière.',([0,45,70],-30,28,260),new=False).move(['servo_bascule'],fr(70),1.7).wait(.3)
ih+=s.scr([((x,70.2,z),B) for x,z in((-29,80.25),(-29,59.75),(-8.3,80.25))],'M2',6,'h15',-150,18,225,off=36);s.end()
s=F.step('Visser le moyeu de queue','Servo au centre, méplat du logement en haut. La queue n\'est pas encore là : le tournevis passe tout droit.',([0,75,70],160,18,240),new=False).move(['moyeu_queue'],bk(60),1.3)
ih+=s.scr([((x,74.1,z),B) for x,z in((4.95,74.95),(-4.95,74.95),(-4.95,65.05),(4.95,65.05))],'M3',6,'h25',160,16,230,first=2.3,nxt=1.4,off=34);s.end()
F.module(kh,sh_)
s=F.step('Fixer la hanche au châssis','La glisser entre les deux bras, puis enfiler un axe de chaque côté : la hanche tourne dessus. 2 vis M3 par axe.',([0,40,75],60,20,340)).move(['hanche','servo_bascule','biellette','rondelle_biellette','moyeu_queue'],bk(90),1.8,screws=ih)
s.move(['axe_hanche_d'],[[50,0,0],[0,0,0]],1.1);s.scr([((48.4,50,z),[1,0,0]) for z in(76.6,63.4)],'M3',8,'h25',60,16,230,first=2.1,nxt=1.3)
s.cam([0,40,75],-60,20,340,t=s.t+.8);s.t+=.8;s.move(['axe_hanche_g'],[[-50,0,0],[0,0,0]],1.1);s.scr([((-48.4,50,z),[-1,0,0]) for z in(76.6,63.4)],'M3',8,'h25',-60,16,230,first=2.1,nxt=1.3);s.end()
s=F.step('Accrocher la biellette au servo','Bague lisse, rondelle, puis une vis à tête bombée à travers le trou du flanc, avant de poser les moteurs. Brancher le servo de bascule.',([30,25,80],50,18,240),new=False).move(['bague_biellette'],[[40,0,0],[0,0,0]],1.2)
s.scr([((33.85,*PS),[1,0,0])],'M3',10,'h20',50,14,230,label='M3 x 10 tête bombée',first=2.4,ghost=['squelette']);s.cam([-10,25,75],-120,24,270,t=s.t+.8);s.t+=.6;s.move(['bus_bascule'],bk(45),1.1).wait(.5);s.end()
# 6
keep0=list(F.placed);ks0=list(F.scr)
MP=((0, 51), (7.794, 64.5), (-7.794, 64.5))
F.module(['platine_d'])
s=F.step('Poser l\'insert des joues','1 insert M3 dans chaque platine de moteur : il recevra la vis de la joue de flanc.',([54,0,80],60,20,280))
ij=s.scr([((55,-8,99.7),[1,0,0])],'M3',5,'iron',60,20,230,kind='insert',first=2.4,far=45,off=25);s.end(.4)
F.module(['moteur_d','moteur_fixe_d'])
s=F.step('Préparer les deux moteurs','Brancher le câble fourni, puis poser la platine : 3 vis pour plastique, au tournevis droit.',([56,0,52],-35,34,340),pose=(0,90,0),new=False).wait(1.0).mark((59,0,70),'Prise du moteur',dur=1.8).wait(1.4).move(['platine_d'],[[-60,0,0],[0,0,0]],1.5,screws=ij)
a6=s.scr([(N((64,y,z+10)),[-1,0,0]) for y,z in MP],'M2,5',10,'h20',[-35,-35,-35],36,215,label='2,5 x 10 plastique',off=30,first=2.6,nxt=1.7);s.end()
F.module(keep0,ks0)
PO=((13.4,99),(-7,106.3))
s=F.step('Accrocher les moteurs au châssis','Châssis debout, calé. Le câble du moteur passe dans la fente. Accrocher le bas de la platine, puis 2 vis par l\'extérieur. Brancher chaque moteur sur la carte avant de passer à l\'autre.',([0,0,80],50,16,420)).move(['moteur_d','moteur_fixe_d','platine_d'],[[100,0,8],[0,0,8],[0,0,0]],2.2,screws=a6+ij).mark((55,0,46),'Deux crochets',dur=1.8).wait(.4)
s.scr([((51.8,y,z),[1,0,0]) for y,z in PO],'M3',10,'h25',[55,55],16,240,off=36,first=2.6,nxt=1.0) if 0 else None
s.scr([((51.8,*PO[0]),[1,0,0])],'M3',10,'h25',55,16,240,off=36,first=2.6);s.scr([((51.8,*PO[1]),[1,0,0])],'M3',6,'h25',60,16,240,off=36,first=1.8)
s.cam([25,-25,62],35,16,260,t=s.t+.4);s.t+=.6;s.move(['cable_roue_d'],fr(45),1.4).mark(N((36.3,-43,61)),'Moteur droit',dur=1.7).wait(1.4)
s.cam([0,0,80],-50,16,420,t=s.t+.6);s.t+=1.0
for y,z in MP:
    F.screws.append(dict(id=f's{F.k}',p=[-64,y,z+10],d=[1,0,0],size='M2,5',len=10,kind='',label='2,5 x 10 plastique'));F.k+=1
F.screws.append(dict(id=f's{F.k}',p=[-65.3,-8,109.7],d=[-1,0,0],size='M3',len=5,kind='insert',label=''));F.k+=1
g6=[f's{F.k-q}' for q in(4,3,2,1)]
s.move(['moteur_g','moteur_fixe_g','platine_g'],[[-100,0,8],[0,0,8],[0,0,0]],1.9,screws=g6)
s.scr([((-51.8,*PO[0]),[-1,0,0])],'M3',10,'h25',-55,16,240,off=36,first=2.2);s.scr([((-51.8,*PO[1]),[-1,0,0])],'M3',6,'h25',-60,16,240,off=36,first=1.6);s.cam([-25,-25,62],-35,16,260,t=s.t+.4);s.t+=.6;s.move(['cable_roue_g'],fr(45),1.4).mark(N((-36.3,-43,61)),'Moteur gauche',dur=1.7).wait(1.4);s.end()
# 7
s=F.step('Visser le Raspberry Pi','Même sens que sur le socle : un plot bloque le Pi à l\'envers. Clipser le bout étroit de la nappe caméra, contacts vers les prises réseau. Puis la réglette avec son ampli collé dessous, puis le câble qui vient de la carte maison.',([0,0,95],35,32,400));s.t=1.6;s.move(['pi5'],up())
a7=s.scr([((x,y,109.2),Z) for x,y in((39,-19),(39,30),(-19,30),(-19,-19))],'M2,5',6,'h20',[35,60,150,-20],[36,40,45,45],205);s.cam([0,0,118],-35,36,320,t=s.t+.8);s.t+=.4;s.move(['nappe_a0'],up(60),1.6).mark(N((-11,19.5,123)),'Loquet : tirer, glisser, repousser',dur=2.2).wait(2.1).move(['reglette','ampli'],up(55),1.3).mark(N((31.6,-2.6,129)),'Ampli, dessous',dur=1.6).wait(1.2);s.cam([4,-32,110],22,26,300,t=s.t+.3);s.t+=.5;s.mark(N((-6.6,-19,139)),'Câble de la carte maison',dur=1.8).wait(1.6).mark(N((13,-28,120)),'Collier de serrage',dur=1.8).wait(1.6);s.end()
km=list(F.placed);sm=list(F.scr)
F.module(['support_charge'])
s=F.step('Visser la carte de charge','Sur la table : 4 vis M2,5, prise tournée vers l\'avant du support. Les plots de 5 mm écartent la carte, qui chauffe, du plastique.',(N((-52,5,135)),-60,22,200)).move(['module_charge'],[[-50,0,0],[0,0,0]],1.4)
imc=s.scr([(N((-55.3,y,z)),[-1,0,0]) for y,z in((11.5,124.6),(11.5,150.6),(-11.5,150.6),(-11.5,124.6))],'M2,5',8,'h20',-60,18,190,first=2.3,nxt=1.3,off=30);s.end()
F.module(km,sm)
s=F.step('Fixer et brancher la carte de charge','Le pion du support entre dans le châssis, à gauche du Pi. 1 vis M3, puis brancher par l\'avant le câble qui attend, venu de la carte maison.',(N((-45,5,130)),-55,28,330),new=False).move(['support_charge','module_charge'],up(),1.7,screws=imc)
s.scr([(N((-51,21.5,118.6)),Z)],'M3',8,'h25',-75,34,230,first=2.4,off=34);s.cam(N([-52,-14,134]),-40,18,220,t=s.t+.5);s.t+=1.2;s.mark(N((-58,-18,137.6)),'Prise à pousser vers l\'arrière',dur=2.2).wait(2.3);s.end()
# 8
kv=list(F.placed);sv=list(F.scr)
F.module(['etagere'])
s=F.step('Monter le ventilateur sur l\'étagère','3 inserts M3, puis le ventilateur, étiquette vers l\'extérieur : il souffle dehors. Le conduit le serre avec 3 vis.',([28,-6,139],60,20,250))
iv=s.scr([((29.1,y,z),[1,0,0]) for y,z in((-18.5,127),(-18.5,151),(5.5,151))],'M3',5,'iron',[60,60,60],20,230,kind='insert',first=2.4,nxt=1.3,far=45,off=25,raw=0)
s.cam([32,-6,139],55,20,250,t=s.t+.4);s.t+=.4;s.move(['ventilateur','fil_ventilo'],[[60,0,0],[0,0,0]],1.4).move(['conduit'],[[50,0,0],[0,0,0]],1.2)
iv+=s.scr([((41.1,y,z),[1,0,0]) for y,z in((-18.5,127),(-18.5,151),(5.5,151))],'M3',16,'h25',[60,60,60],18,230,first=2.4,nxt=1.4,off=34,raw=0);s.end()
F.module(kv,sv)
s_t0=1.6
s=F.step('Poser l\'étagère','Un seul sens possible. Tenir l\'étagère au-dessus, brancher le câble de tête et le ventilateur pendant que la main passe, puis la poser. La nappe, debout, passe dans la fente du devant.',([0,0,115],35,24,400)).move(['cable_tete'],up(45),1.2).mark(N((12.6,-19,139)),'Câble de tête',dur=1.5).wait(1.0).move(['etagere','ventilateur','conduit','fil_ventilo'],[[0,0,110],[0,0,45],[0,0,45],[0,0,45],[0,0,0]],4.6,screws=iv).mark(N((30.5,4,141)),'Prise du ventilateur',dur=1.7,at=s_t0+3.4).wait(.3).mark(N((-9.5,-26,164)),'Nappe dans sa fente',dur=1.8).morph([f'nappe_a{i}' for i in range(8)],1.4)
a8=s.scr([((x,y,128.8),Z) for x,y in((25,-28.5),(21,37),(-21,37),(-25,-28.5))],'M3',8,'h25',[35,140,-140,-35],32,215);s.end()
kb=list(F.placed);sb_=list(F.scr)
F.module(['platine_boutons'])
s=F.step('Préparer la platine des boutons','Souder les 4 fils d\'abord. L\'interrupteur général se clipse par l\'arrière, le bouton marche/veille se bloque avec son écrou.',([0,48,116],155,20,190),hand='À la main, fer à souder').move(['interrupteur'],bk(45),1.4).move(['poussoir'],fr(40),1.3).mark(N((-1,62,128)),'Interrupteur général',dur=1.6).wait(1.2).mark(N((14.2,62,128)),'Marche/veille',dur=1.6).wait(1.4);s.end()
F.module(kb,sb_)
s=F.step('Visser la platine au châssis','2 vis M3 par l\'arrière, puis passer les fils sous les servos et brancher la prise 5 points sur la carte.',([0,45,112],155,18,300)).move(['platine_boutons','interrupteur','poussoir'],bk(70),1.5)
s.scr([((13.7*q,51,106.2),B) for q in(1,-1)],'M3',16,'h25',[160,200],16,230,first=2.3,nxt=1.5);s.cam([10,-20,80],35,18,330,t=s.t+.8);s.t+=.6;s.move(['fils_boutons'],fr(45),1.4).mark(N((-24.6,-44,61)),'Prise 5 points',dur=1.6).wait(.8).cam([-10,20,85],-125,24,330,t=s.t+.1).wait(2.2);s.end()
# 9
k9=list(F.placed);s9=list(F.scr)
F.module(['berceau_hp'])
s=F.step('Monter le haut-parleur dans son support','Sur la table : il descend entre deux glissières, membrane vers l\'avant. Une barrette et 2 vis le ferment par le dessus.',([0,-42,120],-25,26,230)).move(['haut_parleur'],up(60),1.5).move(['barre_hp'],up(45),1.1)
a9b=s.scr([(N((22.2*q,-51.2,148.3)),Z) for q in(1,-1)],'M2,5',10,'h20',[-15,-30],34,185,raw=0);s.end()
F.module(k9,s9)
s9b=None
F.module(['support_capteur'])
s=F.step('Visser le capteur de distance','Sur la table : la carte se pose sur ses deux plots, puce vers l\'avant. 2 vis M2. Son câble est déjà soudé.',([0,-52,98],-25,20,190),new=False).move(['capteur_distance'],fr(45),1.4)
a9c=s.scr([(N((6.35*q,-67.3,106.6)),AV) for q in(1,-1)],'M2',8,'h15',[-20,-30],18,160,off=26);s.end()
F.module(k9,s9)
s=F.step('Fixer haut-parleur et capteur','Les deux supports partagent les mêmes 2 vis M3. La prise du haut-parleur se branche devant, tenue en main ; le capteur sur la carte maison.',([0,-35,110],25,20,330),new=False).move(['haut_parleur','berceau_hp','barre_hp','fils_hp'],fr(),1.5,screws=a9b).move(['support_capteur','capteur_distance','fils_capteur'],fr(),1.5,screws=a9c)
a9=s.scr([((26*q,-45.9,110.6),Z) for q in(1,-1)],'M3',12,'h25',[30,-30],30,220);s.cam([0,-45,78],20,16,250,t=s.t+.4);s.t+=1.2;s.mark(N((13,-44,119.5)),'Prise en ligne',dur=1.8).wait(1.6).mark(N((17.9,-43,81)),'Capteur',dur=1.8).wait(1.6);s.end()
# 14
s=F.step('Remonter le servo de cou','Brancher sa prise, sous lui, puis le descendre, axe vers l\'avant. La bride et ses 2 vis, puis la prise du cou : le câble des servos descend jusqu\'à la carte maison.',([0,5,135],145,28,340)).move(['servo_cou'],up(),1.5).move(['bride_cou'],up(60),1.2)
a14=s.scr([((22*q,29,131.8),Z) for q in(1,-1)],'M3',8,'h25',[140,-140],30,215);s.move(['connecteur_cou'],up(50),1.0,wait=.1);s.cam([-6,-25,105],-28,20,330,t=s.t+.3);s.t+=.5;s.move(['cable_cou'],fr(45),1.4).mark(N((-9,-46,83)),'Carte maison',dur=1.7).wait(.5).mark((-12.6,-31,105.6),'Collier de serrage',dur=1.8).wait(1.6);s.end()
# 15
s=F.step('Visser le cou','Fente vers l\'avant, servo au centre. Le cou descend autour de la nappe : son bout large, encore libre, traverse la fente.',([0,0,160],0,45,360)).move(['cou'],up(),1.5).mark((0,-16.4,171),'Fente devant',dur=1.6,r=30)
a15=s.scr([((x,y,165.5),Z) for x,y in((4.95,-4.95),(4.95,4.95),(-4.95,4.95),(-4.95,-4.95))],'M3',6,'h25',15,54,225,first=2.4,nxt=1.5,off=32,ghost=['cou']);s.end()
s=F.step('Visser le servo de tête','Axe à droite du chat, 2 vis M2 dans chaque flanc.',([0,0,190],40,24,360),new=False).move(['servo_tete'],up(),1.5)
a16=s.scr([((20.3,10.25,187),[1,0,0]),((20.3,-10.25,187),[1,0,0]),((-17.6,-10.25,183.2),[-1,0,0]),((-17.6,10.25,183.2),[-1,0,0])],'M2',6,'h15',[70,60,-60,-70],16,235,off=40,far=65,ghost=['cou'],first=2.2,nxt=1.4);s.cam([-10,-5,200],-45,24,270,t=s.t+.9);s.t+=.6;s.move(['bus_servo_tete'],[[-45,-30,10],[0,0,0]],1.2).wait(.3).morph(['nappe_a7']+[f'nappe_c{i}' for i in range(1,8)],1.2);s.end()
# 16
s=F.step('Poser la tête','Elle descend autour de la nappe. 3 vis dans chaque palonnier, puis clipser le bout large sur la caméra et passer le câble du cou derrière la nappe.',([0,0,195],35,16,430)).move(tete,up(95),1.9)
s.scr([((q*x,y,z),[q,0,0]) for q,x in((1,23.5),(-1,20.5)) for y,z in((-4.95,220.95),(-4.95,211.05),(4.95,211.05))],'M3',6,'h25',[55,55,60,-55,-55,-60],12,245,off=34,first=2.4,nxt=1.4);s.cam([0,0,205],-25,14,430,h=1.0,t=s.t);s.t+=1.0;s.morph(['nappe_c7']+[f'nappe_f{i}' for i in range(1,15)]+['nappe_camera'],2.6).mark(N((0,-58,256)),'Loquet : tirer, glisser, repousser',dur=2.2).wait(2.0);s.move(['fils_cou'],[[40,-22,12],[0,0,0]],1.6).wait(.5)
s.d['act'];s.end()
s=F.step('Fermer la tête','Le masque, puis le crâne et ses 2 vis par l\'arrière.',([0,0,215],35,14,430),new=False).move(['masque','truffe'],fr(85),1.5).cam([0,10,220],140,22,410,h=1.4,t=s.t if 0 else 4.0)
s.t=4.0;s.move(['crane','toucher_tete','fil_toucher'],[seam*85,[0,0,0]],1.6)
cr=[(N(A([72.3*q,0,241.33])+yv*4.7+seam*5),seam) for q in(1,-1)]
s.scr(cr,'M3',10,'h25',[140,-140],30,265,off=30,far=70,ghost=['crane']);s.end()
from ears35 import *
s=ears(F,F.step(*T1,([0,0,262],0,20,380),new=False))
s=ears2(F,F.step(*T2,([0,0,262],0,18,380),new=False))
# 17
s=F.step('Glisser la coque du dos','Elle vient par l\'arrière, sans démonter la tête. Le fil du collier sort par le trou du dos, les fils du collier et de la caresse se branchent aussitôt devant.',([0,10,130],140,16,560)).move(['haut','toucher_dos'],bk(105),2).cam([0,-10,110],-40,18,420,t=s.t+3.3 if 0 else 4.4)
s.t=4.8;s.move(['fil_dos','fils_collier'],fr(45),1.3).wait(.4);s.end()
s=F.step('Visser la coque du dos','Coucher le chat sur le dos, sur un tissu : 2 vis par-dessous. La queue se pose après.',([0,0,90],25,20,420),pose=BACK,new=False);s.t=1.4
s.scr([((16*q,33.5,28),D) for q in(-1,1)],'M3',8,'h25',[-25,25],26,260,off=36);s.end()
s=F.step('Fermer les flancs','Une joue de chaque côté bouche l\'espace entre patte et roue. Elle glisse par l\'avant, languette sous le bord du dos, puis 1 vis M3.',([30,-10,75],50,14,400)).move(['joue_d'],fr(95),1.9).mark(N((54,5,44)),'Languette',dur=1.6).wait(.6)
s.scr([((56.8,-8,99.7),[1,0,0])],'M3',6,'h25',55,16,260,off=34,first=2.3);s.cam([-30,-10,75],-50,14,400,t=s.t+.9);s.t+=.9
s.move(['joue_g'],fr(95),1.7);s.scr([((-56.8,-8,99.7),[-1,0,0])],'M3',6,'h25',-55,16,260,off=34,first=2.2);s.end()
kk=list(F.placed);sk=list(F.scr)
F.module(['queue'])
s=F.step('Poser les inserts de la queue','3 inserts M3 dans la base : un de chaque côté du tenon, un dessous pour le patin.',(N([0,110,70]),60,18,330))
iq=s.scr([((9.3*q,84,70),[q,0,0]) for q in(1,-1)],'M3',5,'iron',[60,120],20,230,kind='insert',first=2.2,nxt=1.6,far=45,off=25)
s.cam(N([0,133,32]),60,-25,280,t=s.t+.4);iq+=s.scr([((0,114,15.3),D)],'M3',5,'iron',60,-22,230,kind='insert',first=2.2,far=45,off=25);s.end(.4)
F.module(['bout'])
s=F.step('Inserts du bout de queue','2 inserts M3 dans son tenon, un de chaque côté, à deux hauteurs.',(N([0,167,150]),60,16,330),new=False)
ib=s.scr([((6*q,149,z),[q,0,0]) for q,z in((1,94),(-1,87))],'M3',5,'iron',[60,120],18,240,kind='insert',first=2.2,nxt=1.6,far=45,off=25);s.end(.4)
F.module(['queue'],iq)
s=F.step('Fixer le bout de queue','Le tenon à méplat descend de 18 mm dans la base : un seul sens. Puis une vis M3 de chaque côté.',(N([0,155,115]),60,18,400)).move(['bout'],up(60),1.9,screws=ib)
iq+=ib+s.scr([((7.8*q,149,z),[q,0,0]) for q,z in((1,94),(-1,87))],'M3',8,'h25',[60,120],16,250,first=2.4,nxt=1.8,off=34);s.end()
s=F.step('Visser le patin','Son téton le centre sous la queue. Une vis M3 par le dessous, tête enfoncée de 6 mm : elle ne frotte pas au sol.',(N([0,133,18]),60,-25,320),new=False,pose=(180,0,0)).move(['patin'],dn(50),1.6)
iq+=s.scr([((0,114,8),D)],'M3',12,'h25',60,30,250,first=2.6,off=34);s.end()
F.module(kk,sk)
s=F.step('Emboîter la queue','Le bout aminci guide le tenon, méplat vers le haut : un seul sens. Pousser jusqu\'à l\'épaulement. Puis une vis M3 de chaque côté. Pour l\'enlever plus tard, il suffit de ces 2 vis.',([0,85,70],115,18,330)).move(['queue','bout','patin'],bk(70),2.4,screws=iq).mark(N((0,98,94)),'Épaulement au contact',dur=1.8).wait(1.2)
s.scr([((11.5*q,84,70),[q,0,0]) for q in(1,-1)],'M3',8,'h25',[70,110],18,270,first=2.4,nxt=1.8,off=34);s.cam([0,60,110],140,16,560,h=1,t=s.t).wait(.6);s.end()
keep=list(F.placed);ks=list(F.scr)
# 11
F.module(['porte_prises'])
s=F.step('Préparer le porte-prises','Trois contacts de recharge, puis la prise USB-C avec 2 petites vis.',([0,-48,55],25,24,170)).move(['contact_dock_g','contact_dock_c','contact_dock'],fr(35),1.3).move(['usb_c'],up(35),1.2)
a11=s.scr([(N((7.6*q,-63.7,70.35)),Z) for q in(1,-1)],'M2',5,'h15',[30,-30],30,165,off=22);s.cam([0,-45,57],150,26,190,t=s.t+1.0);s.t+=.8;s.move(['cable_charge'],bk(40),1.3).mark(N((-8,-44,60)),'Un seul câble de charge',dur=1.6).wait(1.4);s.end()
pp=['cable_charge','porte_prises','contact_dock_g','contact_dock_c','contact_dock','usb_c']
F.module(keep,ks)
s=F.step('Visser le porte-prises','Seulement maintenant : il gênerait l\'accès aux prises basses. Brancher son câble sur la carte, puis le visser au cadre.',([0,-40,60],30,14,330)).move(pp,fr(70),1.5,screws=a11)
a12=s.scr([((8.5*q,-48.5,45.2),AV) for q in(1,-1)],'M2,5',8,'h20',[35,-35],12,220,off=34);s.end()
# 20
s=F.step('Fermer le poitrail','Vérifier qu\'aucun câble n\'est pincé, puis glisser la coque par l\'avant. Rien à débrancher : le capteur reste sur le châssis.',([0,-10,120],35,14,540)).move(['bas'],fr(100),2).wait(.6);s.end()
s=F.step('Visser le poitrail','Coucher le chat sur le côté, sur un tissu : 2 vis par-dessous.',([0,0,80],-65,20,470),pose=SIDE,new=False);s.t=1.5
s.scr([((16*q,-33.5,28),D) for q in(-1,1)],'M3',8,'h25',-60,22,270,off=36);s.end()
# 21
s=F.step('Clipser le collier','Brancher son fil, qui sort derrière le cou. Il s\'écarte un peu pour passer le cou, puis se referme.',([0,0,160],35,20,430));s.t=1.4;s.move(['collier'],fr(80),1.9);s.d['moves'][-1]['flex']=.8;s.wait(.6);s.end()
# 22
PT=((-27.05,94.95),(-36.95,94.95),(-36.95,85.05))
s=F.step('Monter les pattes','Présenter la patte par l\'avant, puis la pousser sur l\'axe. 3 vis M3 x 6 par patte, au fond des puits.',([15,-30,85],50,14,400)).move(['patte_d'],[[3.6,-85,0],[3.6,0,0],[0,0,0]],2)
s.scr([((49,y,z),[1,0,0]) for y,z in PT],'M3',6,'h25',55,16,260,off=30,first=2.3,nxt=1.4,ghost=['patte_d']);s.cam([-15,-30,85],-50,14,400,t=s.t+1.1);s.t+=1.1
s.move(['patte_g'],[[-3.6,-85,0],[-3.6,0,0],[0,0,0]],1.7);s.scr([((-49,y,z),[-1,0,0]) for y,z in PT],'M3',6,'h25',-55,16,260,off=30,first=2.2,nxt=1.4,ghost=['patte_g']);s.end()
# 23
keep1=list(F.placed);ks1=list(F.scr)
C3=((0,48),(19.05,81),(-19.05,81))
CQ=((.97094,.23932),(-.56806,.82298),(-.12054,-.99271))
RS=[(61.5*c,70+61.5*q,c,q) for c,q in CQ];RI=[(62*c,70+62*q,c,q) for c,q in CQ]
F.module(['roue_d'])
s=F.step('Préparer les roues','3 inserts M3 dans la tranche de chaque jante, à enfoncer de 3 mm. Y visser les 3 vis sans tête M3 x 25 à ras, puis enfiler le pneu, trous en face.',([75,0,60],35,30,420),pose=(0,-90,0))
ir=s.scr([(N((81.5,y,z)),[0,c,q]) for y,z,c,q in RI],'M3',5,'iron',[144,-5,33],24,300,kind='insert',first=2.4,nxt=1.7,far=45,off=25);ig=s.scr([(N((81.5,y+3*c,z+3*q)),[0,c,q]) for y,z,c,q in RS],'M3',25,'h15',[144,-5,33],24,300,kind='grub',label='M3 x 25 sans tête',off=40,first=1.8,nxt=1.3);s.cam([75,0,60],35,30,420,t=s.t+.6);s.t+=.6;s.move(['pneu_d'],[[70,0,0],[0,0,0]],1.4).wait(.3);s.end()
F.module(['cabochon_d'])
s=F.step('Visser les cabochons','3 vis M3 par l\'intérieur de chaque roue.',([75,0,60],-35,38,400),pose=(0,90,0),new=False).move(['roue_d','pneu_d'],[[-75,0,0],[0,0,0]],1.6,screws=ir+ig)
ic=s.scr([(N((97,y,z)),[-1,0,0]) for y,z in C3],'M3',10,'h25',[-35,-35,-35],44,280,off=40,first=2.4,nxt=1.5);s.end()
F.module(keep1,ks1)
s=F.step('Bloquer les roues','Coucher le chat sur un tissu. Tourner la roue pour que ses nervures entrent dans les creux du moteur, puis serrer les 3 vis sans tête à travers le pneu.',([60,0,95],35,28,560),pose=(0,-90,0)).move(['roue_d','pneu_d','cabochon_d'],[[80,0,0],[0,0,0]],1.8,screws=ir+ic+ig)
s.scr([(N((81.5,y,z)),[0,c,q]) for y,z,c,q in RS],'M3',25,'h15',[144,-5,33],24,330,kind='grub',label='M3 x 25 sans tête',off=40,far=0,reach=2.5,first=2.4,nxt=1.8,ghost=['pneu_d']);s.end()
gi=[]
for y,z,c,q in RI:
    F.screws.append(dict(id=f's{F.k}',p=[-81.5,y,z],d=[0,c,q],size='M3',len=5,kind='insert',label=''));gi.append(f's{F.k}');F.k+=1
for y,z,c,q in RS:
    F.screws.append(dict(id=f's{F.k}',p=[-81.5,y+3*c,z+3*q],d=[0,c,q],size='M3',len=25,kind='grub',label='M3 x 25 sans tête'));gi.append(f's{F.k}');F.k+=1
for y,z in C3:
    F.screws.append(dict(id=f's{F.k}',p=[-97,y,z],d=[1,0,0],size='M3',len=10,kind='',label=''));gi.append(f's{F.k}');F.k+=1
s=F.step('Bloquer les roues','Retourner le chat et faire pareil de l\'autre côté.',([-60,0,95],-35,28,560),pose=(0,90,0),new=False).move(['roue_g','pneu_g','cabochon_g'],[[-80,0,0],[0,0,0]],1.8,screws=gi)
s.scr([(N((-81.5,y,z)),[0,c,q]) for y,z,c,q in RS],'M3',25,'h15',[116,5,-33],24,330,kind='grub',label='M3 x 25 sans tête',off=40,far=0,reach=2.5,first=2.2,nxt=1.7,ghost=['pneu_g']);s.end()
# 24
s=F.step('Placer la batterie en dernier','Seulement après tous les essais, et après relecture du circuit par une personne qualifiée. Ses fils descendent dans l\'encoche du cadre.',([0,0,60],-62,20,420),pose=SIDE);s.t=1.5
s.move(['batterie'],dn(),1.8).move(['fils_batterie','prise_batterie'],dn(50),1.3).move(['trappe'],dn(70),1.5)
s.scr([((0,33.5*q,28),D) for q in(-1,1)],'M3',8,'h25',-60,22,270,off=36);s.end()
s=F.step('Le robot est monté','Après la première heure de roulage, contrôler le serrage de toutes les vis.',([0,10,150],35,14,620),new=False,kick='TERMINÉ',notool=1);s.cam([0,10,150],-35,14,600,h=4.5,t=6);s.t=6;s.end(.3)
F.save('build/film/body37/film.json',TOOLS)
for w in lib35.WARN:print(w)
print('jamais montrées :',[c[0] for c in lib35.CAND if c[0] not in lib35.USED])
