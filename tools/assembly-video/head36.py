import sys;sys.path.insert(0,'build/f35')
from lib35 import *;import lib35;lib35.MODE='head';import numpy as np
A=np.array;Z=[0,0,1];D=[0,0,-1];F=Film();up=lambda h=85:[[0,0,h],[0,0,0]]
E=lambda s:A([s*.425,0,.905]);seam=A([0,.7315,.6818]);yv=A([0,.6818,-.7315])
allp='ventilateur conduit fil_ventilo socle adaptateur pont pi5 entretoise_1 entretoise_2 entretoise_3 entretoise_4 haut_parleur etagere servo_cou bride_cou connecteur_cou cou servo_tete etrier servo_oreille_d servo_oreille_g carte_tete chassis_face camera oeil_d oeil_g iris_d iris_g reflet_d reflet_g truffe masque crane toucher_tete oreille_d oreille_g insert_d insert_g moyeu_d moyeu_g coque_avant coque_arriere nappe_camera barre_hp reglette ampli fils_cou cable_tete cable_bus cable_uart fils_hp cable_usb_c cable_12v fils_oeil_d fils_oeil_g fils_oreille_d fils_oreille_g fil_toucher bus_servo_tete'.split()
ST=[f'entretoise_{i}' for i in(1,2,3,4)]
# titre
F.module(allp)
s=F.step('Monter la tête sur son socle','Outils : fer à souder, tournevis six pans 2,5, 2 et 1,5 mm, petit cruciforme.',([0,0,185],-28,14,500),new=False,kick='FILM DE MONTAGE',notool=1);s.cam([0,0,185],28,14,490,h=5,t=5.4);s.t=5.4;s.end(.2)
# 1 inserts
F.module(['socle'])
s=F.step('Poser les inserts laiton','Dans chaque colonne du socle : chauffer, enfoncer droit, laisser refroidir.',([0,0,92],25,38,330))
i1=s.scr([((50,-25,102),Z),((50,25,102),Z),((-50,32,102),Z),((-50,-25,102),Z)],'M3',5,'iron',[30,40,-30,-30],28,240,kind='insert',first=2.6,nxt=1.5,far=45,off=25);s.end(.4)
s=F.step('Inserts sous le socle','Retourner le socle : 4 inserts pour les vis des coques.',([0,0,80],25,38,330),pose=(180,0,0),new=False)
i2=s.scr([((35,60,78.4),D),((35,-60,78.4),D),((-35,-60,78.4),D),((-35,60,78.4),D)],'M3',5,'iron',[25,25,-25,-25],30,250,kind='insert',first=2.0,nxt=1.4,far=45,off=25);s.end(.4)
F.module(['etagere'])
s=F.step("Inserts de l'étagère",'2 inserts pour la bride du servo de cou.',([0,10,135],150,34,250),new=False)
i3=s.scr([((22,29,126.2),Z),((-22,29,126.2),Z)],'M3',5,'iron',[170,-172],34,230,kind='insert',first=2.2,nxt=1.6,far=45,off=25);s.end(.4)
F.module(['masque'])
P=[N(A([72.3*q,0,231.33])+yv*4.7) for q in(1,-1)]
s=F.step('Inserts du masque','2 inserts dans la tranche, un de chaque côté.',([0,-20,215],180,20,330),pose=(47,0,0),new=False)
i4=s.scr([(p,seam) for p in P],'M3',5,'iron',[25,-25],30,250,kind='insert',first=2.2,nxt=1.6,far=45,off=25);s.end(.4)
# 2
F.module(['socle'],i1+i2)
s=F.step("Visser l'adaptateur de servos","Prise ronde vers l'arrière. Attention : pas de détrompeur sur cette carte.",([0,20,88],150,35,300)).move(['adaptateur'],up()).mark((-8,64,92),"Prise vers l'arrière",at=1.6)
a2=s.scr([((x,y,86.6),Z) for x,y in((18.5,60.5),(-18.5,60.5),(-18.5,32.5),(18.5,32.5))],'M2',6,'h15',150,34,190);s.end()
s=F.step("Brancher le 12 V des servos",'La prise ronde se branche par l\'arrière.',([0,45,90],155,32,290),new=False).move(['cable_12v'],[[0,70,0],[0,0,0]],1.5).wait(.4);s.end()
# 3
F.module(ST)
s=F.step('Fixer les entretoises au pont','À faire avant de poser le pont : après, ces vis sont cachées. 4 vis à tête fraisée, noyées dans le pont retourné, posé sur les 4 entretoises.',([0,0,112],25,32,330),pose=(180,0,0)).move(['pont'],[[0,0,-80],[0,0,0]])
a3=s.scr([((x,y,102),D) for x,y in((25,-28.5),(21,37),(-21,37),(-25,-28.5))],'M3',8,'h25',[25,25,-25,-25],32,190);s.end()
# 4
F.module(['socle','adaptateur','cable_12v'],i1+i2+a2)
s=F.step('Poser le pont sur le socle',"Passer les 2 câbles des servos par l'ouverture avant, les brancher sur l'adaptateur, puis poser. Un seul sens possible.",([0,0,105],-30,32,330)).mark((-50,32,102),'Colonne décalée',at=.4,dur=2).move(['pont','cable_bus','cable_uart']+ST,up(95),1.8,screws=a3)
a4=s.scr([((x,y,105.6),Z) for x,y in((-50,32),(-50,-25),(50,-25),(50,25))],'M3',10,'h25',[-35,-30,30,35],32,190);s.end()
# 5
s=F.step('Visser le Raspberry Pi',"Prises USB à gauche du chat. À l'envers, un plot l'arrête. Ventilateur et carte microSD déjà posés.",([0,0,112],35,36,310)).mark((45.7,20,115),"Plot d'arrêt",at=.8,dur=2.2).move(['pi5'],up())
a5=s.scr([((x,y,109.2),Z) for x,y in((39,-19),(39,30),(-19,30),(-19,-19))],'M2,5',6,'h20',[35,60,150,-20],[36,40,45,45],185);s.end()
# 6
s=F.step('Glisser le haut-parleur',"Membrane vers l'avant. Son cadre descend entre deux glissières, puis une barrette et 2 vis le ferment par le dessus.",([0,-40,122],-25,24,250)).move(['haut_parleur'],up(70)).move(['barre_hp'],up(50),1.1)
s.scr([(N((22.2*q,-51.7,140.3)),Z) for q in(1,-1)],'M2,5',10,'h20',[-15,-30],34,190,raw=0);s.end()
s=F.step("Brancher la nappe caméra","Elle est en une seule pièce. Bout étroit sur le Pi, contacts vers les prises réseau : tirer le loquet, glisser, repousser. L'autre bout reste libre.",(N([-11,5,125]),-40,38,300),hand='À la main').move(['nappe_a0'],up(60),1.8).mark(N((-11,19.5,113)),'Loquet du Pi',dur=2.2).wait(2.3);s.end()
s=F.step('Poser la réglette et son ampli',"L'ampli est déjà collé et attaché sous la réglette. Elle s'enfonce sur les broches du Pi. Toutes les prises ont des tailles différentes.",([8,-15,122],25,42,240),hand='À la main').move(['reglette','ampli'],up(55),1.5).mark(N((31.6,-2.6,119)),"Ampli, dessous",dur=1.8).wait(1).move(['fils_hp'],up(50),1.3).wait(.4);s.end()
# 7
kv=list(F.placed);sv=list(F.scr)
F.module(['etagere'],i3)
s=F.step("Monter le ventilateur sur l'étagère","3 inserts M3, puis le ventilateur, étiquette vers l'extérieur : il souffle dehors. Le conduit le serre avec 3 vis.",([28,-6,139],60,20,250))
iv=s.scr([((29.1,y,z),[1,0,0]) for y,z in((-18.5,127),(-18.5,151),(5.5,151))],'M3',5,'iron',[60,60,60],20,230,kind='insert',first=2.4,nxt=1.3,far=45,off=25,raw=0)
s.cam([32,-6,139],55,20,250,t=s.t+.4);s.t+=.4;s.move(['ventilateur','fil_ventilo'],[[60,0,0],[0,0,0]],1.4).move(['conduit'],[[60,0,0],[0,0,0]],1.2)
iv+=s.scr([((41.1,y,z),[1,0,0]) for y,z in((-18.5,127),(-18.5,151),(5.5,151))],'M3',16,'h25',[60,60,60],18,230,first=2.4,nxt=1.4,off=34,raw=0);s.end()
F.module(kv,sv)
s=F.step("Poser l'étagère du cou","L'écart des trous change entre l'avant et l'arrière : elle n'a qu'un sens. La tenir au-dessus, brancher le câble de tête et le ventilateur sur la réglette, puis la poser. La nappe, debout, passe dans la fente du devant.",([0,0,125],35,24,360)).move(['cable_tete'],up(45),1.2).wait(.6).move(['etagere','ventilateur','conduit','fil_ventilo'],[[0,0,110],[0,0,45],[0,0,45],[0,0,45],[0,0,0]],4.6,screws=i3+iv).mark(N((30.5,4,131)),'Prise du ventilateur',dur=1.7,at=5.4).wait(.3).mark(N((25,-28.5,154)),'Avant : 50 mm',dur=1.8).mark(N((21,37,154)),'Arrière : 42 mm',dur=1.8).wait(1.9).mark(N((-9.5,-26,154)),'Nappe dans sa fente',dur=1.8).morph([f'nappe_a{i}' for i in range(8)],1.4)
a7=s.scr([((x,y,128.8),Z) for x,y in((25,-28.5),(21,37),(-21,37),(-25,-28.5))],'M3',8,'h25',[35,140,-140,-35],32,190);s.end()
# 8
s=F.step('Descendre le servo de cou',"Brancher d'abord sa prise, sous lui, puis le descendre, axe vers l'avant. Numéro et centre déjà réglés.",([0,0,140],40,28,300)).move(['servo_cou'],up(),1.8).mark((0,0,161.5),"Axe vers l'avant",dur=2.2).wait(1.6);s.end()
# 9
s=F.step('Fermer la bride du servo','Elle ne descend pas si le servo est monté à l\'envers.',([0,20,140],145,30,280)).move(['bride_cou'],up(70))
a9=s.scr([((22*q,29,131.8),Z) for q in(1,-1)],'M3',8,'h25',[140,-140],30,190)
s.cam([-20,0,135],-60,32,260).move(['connecteur_cou'],up(60),1.2).mark((-24,0,137),'Prise du cou : deux clips',dur=1.8).wait(.6);s.end()
# 10
s=F.step('Visser le cou','Fente vers l\'avant, servo au centre. Le cou descend autour de la nappe : son bout large, encore libre, traverse la fente.',([0,0,165],0,48,330)).move(['cou'],up(90),1.7).mark((0,-16.4,171),'Fente devant',dur=2,r=30)
s.wait(.8);a10=s.scr([((x,y,165.5),Z) for x,y in((4.95,-4.95),(4.95,4.95),(-4.95,4.95),(-4.95,-4.95))],'M3',6,'h25',15,54,225,first=2.4,nxt=1.5,off=32,ghost=['cou']);s.end()
# 11
s=F.step('Visser le servo de tête','Axe à droite du chat. 2 vis M2 dans chaque flanc, par les puits du cou.',([0,0,195],40,26,320)).move(['servo_tete'],up(90),1.7).mark((20,0,216),'Axe à droite',dur=1.8).wait(1.0)
a11=s.scr([((20.3,10.25,187),[1,0,0]),((20.3,-10.25,187),[1,0,0]),((-17.6,-10.25,183.2),[-1,0,0]),((-17.6,10.25,183.2),[-1,0,0])],'M2',6,'h15',[70,60,-60,-70],16,235,off=40,far=65,ghost=['cou']);s.cam([-10,-5,200],-45,24,250,t=s.t+.9);s.t+=.6;s.morph(['nappe_a7']+[f'nappe_c{i}' for i in range(1,8)],1.0);s.move(['bus_servo_tete'],[[-45,-30,10],[0,0,0]],1.3).wait(.4);s.end()
base1=list(F.placed);bs=list(F.scr)
# 12 tête
F.module(['etrier'])
s=F.step("Poser les servos d'oreilles",'Le servo pose ses deux pattes percées sur la platine. 1 vis dans chaque patte.',([0,0,232],25,24,300)).cam([20,5,240],35,24,230,t=1.6)
s.move(['servo_oreille_d'],[E(1)*55,[0,0,0]],1.3)
def ear(q):
    z=E(q);return [(N(A([51.3*q,7,291.7])+A([0,y,0])-z*15.4),z) for y in(-8.4,19.4)]
s.mark(ear(1)[1][0],'Patte percée',dur=1.7).wait(1.5);b1=s.scr(ear(1),'M2',8,'ph',[30,60],28,180,kind='ph',label='Vis du servo');s.cam([-20,5,240],-35,24,230,t=s.t+.9);s.wait(.4).move(['servo_oreille_g'],[E(-1)*55,[0,0,0]],1.2)
b1+=s.scr(ear(-1),'M2',8,'ph',[-30,-60],28,180,kind='ph',label='Vis du servo',first=1.8);s.end()
# 13
s=F.step('Visser la carte de tête','Ses deux trous sont décalés : elle n\'a qu\'un sens.',([0,0,248],25,36,240)).move(['carte_tete'],up(60)).mark(N((13.5,7.4,289)),'Trou décalé',dur=1.6).mark(N((-13.5,2,289)),'Trou décalé',dur=1.6)
b2=s.scr([((13.5,7.4,250.6),Z),((-13.5,2,250.6),Z)],'M2',6,'h15',[25,-25],36,180)
s.cam([0,15,245],150,34,270,t=s.t+1.0);s.t+=.8;s.mark((38,28.8,226),"Câble de l'oreille",dur=1.8).move(['fils_oreille_d','fils_oreille_g'],[[0,45,15],[0,0,0]],1.4).wait(.4);s.end()
# 14
s=F.step("Visser la face sur l'étrier","2 vis à tête bombée par l'avant. À faire avant les écrans, qui les recouvrent : une tête haute les toucherait.",([0,-20,225],25,14,300)).move(['chassis_face'],[[0,-80,0],[0,0,0]])
b3=s.scr([((20.6*q,-41.2,236.5),[0,-1,0]) for q in(1,-1)],'M2,5',8,'h20',[38,-38],16,200);s.end()
# 15
s=F.step('Visser la caméra','Prise de la nappe vers le haut. À l\'envers, le masque ne se ferme pas.',([0,-45,208],25,14,230)).move(['camera'],[[0,-70,0],[0,0,0]]).mark((0,-49,212),'Nappe en haut',dur=1.8)
b4=s.scr([((x,-52,z),[0,-1,0]) for x,z in((10.5,206),(-10.5,206),(-10.5,193.5),(10.5,193.5))],'M2',6,'h15',32,14,175);s.end()
# 16
s=F.step('Clipser les deux écrans','Pousser jusqu\'au clic. Connecteur vers le bas, dans l\'ouverture.',([0,-40,222],20,12,290))
for q in 'dg': s.move([f'oeil_{q}',f'iris_{q}',f'reflet_{q}'],[[0,-55,0],[0,-5,0],[0,0,0]],1.3)
s.mark((33,-45,206),'Connecteur en bas',dur=1.8).wait(.8)
s.cam([0,-20,235],30,34,290,t=s.t+1.0);s.t+=.7;s.move(['fils_oeil_d','fils_oeil_g'],up(55),1.4).wait(.4);s.end()
s=F.step('Tester avant de fermer','Yeux, caméra et oreilles doivent répondre. On continue seulement si tout marche.',([0,-20,225],-25,16,300),hand='Test électrique');s.cam([0,-20,225],25,16,300,h=3.4,t=4.6);s.t=4.6;s.end(.3)
head=list(F.placed);hs=list(F.scr)
# 18
F.module(base1,bs)
s=F.step('Poser la tête sur le cou','Elle descend autour de la nappe. L\'axe du servo n\'entre qu\'à droite : un bossage bloque l\'autre côté. 3 vis par palonnier.',([0,0,195],35,18,400)).move(head,up(95),2.0,screws=hs).mark((23,0,216),"Trou de l'axe",dur=1.6).wait(.6)
a18=s.scr([((q*x,y,z),[q,0,0]) for q,x in((1,23.5),(-1,20.5)) for y,z in((-4.95,220.95),(-4.95,211.05),(4.95,211.05))],'M3',6,'h25',[55,55,60,-55,-55,-60],12,235,off=34,first=2.4,nxt=1.4);s.end()
# 19
s=F.step('Brancher la caméra et le câble du cou',"Courber la nappe vers l'avant et clipser son bout large sur la caméra, contacts vers la carte. Passer ensuite le câble du cou derrière elle. Tourner la tête à la main sur toute sa course.",([0,-15,200],25,26,290)).morph(['nappe_c7']+[f'nappe_f{i}' for i in range(1,15)]+['nappe_camera'],2.8).mark(N((0,-58,246)),'Loquet : tirer, glisser, repousser',dur=2.2).wait(2.2).move(['fils_cou'],[[40,-22,12],[0,0,0]],1.6).wait(.8);s.end()
keep=list(F.placed);ks=list(F.scr)
# 20
F.module(['masque'],i4)
s=F.step('Glisser la truffe','Elle entre par l\'intérieur du masque.',([0,-45,210],150,22,260)).move(['truffe'],[[0,55,0],[0,0,0]],1.6).cam([0,-45,210],25,12,260,h=1.6,t=s.t+1.7);s.t+=1.7;s.end(.8)
F.module(keep,ks)
s=F.step('Fermer le masque','Il vient par l\'avant, sans vis : c\'est le crâne qui le bloque.',([0,-10,205],35,14,370)).move(['masque','truffe'],[[0,-85,0],[0,0,0]],1.9,screws=i4).wait(.8);s.end()
# 21
s=F.step('Fermer le crâne','La languette passe sous le front, puis 2 vis par l\'arrière. Brancher avant le fil de caresse.',([0,10,220],140,24,380)).move(['crane','toucher_tete','fil_toucher'],[seam*85,[0,0,0]],1.9).cam([0,-5,225],62,24,330,h=1.2,t=s.t+1.3).ghost(['crane','masque'],s.t+.6,s.t+4.4)
s.t+=1.5;s.mark((0,-38.9,243),'Languette sous le front',dur=2.2).wait(2.3)
s.scr([(N(A(p)+seam*5),seam) for p in P],'M3',10,'h25',[140,-140],30,260,off=30,far=70,first=3.0,nxt=2.2,ghost=['crane']);s.end()
# 22
import ears35;ears35.DZ=32.5
from ears35 import *
s=ears(F,F.step(*T1,([0,0,262],0,20,340)))
s=ears2(F,F.step(*T2,([0,0,262],0,18,340),new=False))
s=F.step("Brancher l'alimentation du Pi",'Le câble USB-C entre par l\'arrière du socle.',([15,40,108],140,28,300)).move(['cable_usb_c'],[[0,70,0],[0,0,0]],1.6).wait(.6);s.end()
# 23
s=F.step('Glisser les deux coques','L\'arrière d\'abord, puis l\'avant : ses fentes ne vont que devant.',([0,0,172],60,16,490)).move(['coque_arriere'],[[0,95,0],[0,0,0]],1.7).cam([0,0,150],30,16,430,t=s.t+.6).move(['coque_avant'],[[0,-95,0],[0,0,0]],1.7).wait(.4);s.end()
s=F.step('Visser les coques','Coucher le chat sur le dos, sur un tissu : 4 vis par-dessous.',([0,0,100],25,22,330),pose=(-90,0,0),new=False)
s.t=1.3;s.scr([((x,y,75),D) for x,y in((35,-60),(-35,-60),(-35,60),(35,60))],'M3',8,'h25',[25,-25,-25,25],22,230);s.end()
s=F.step('La tête est montée','Reste à lester le socle, environ 500 g, puis à charger le programme.',([0,0,185],30,14,500),new=False,kick='TERMINÉ',notool=1);s.cam([0,0,185],-28,14,490,h=4.5,t=6);s.t=6;s.end(.3)
F.save('build/film/head36/film.json',TOOLS)
for w in lib35.WARN:print(w)
