import numpy as np
from lib35 import N
DZ=42.5
def ears(F,s,dist=300):
    """moyeu vissé sur l'axe, puis oreille enfilée et bloquée par 2 vis"""
    E=lambda q:np.array([q*.425,0,.905]);O=lambda q:np.array([51.3*q,7,259.2+DZ]);X=lambda q:np.array([.905*q,0,-.425])
    for q,n in((1,'d'),(-1,'g')):
        s.cam([20*q,5,262],30*q,24,dist-40,t=s.t+(.1 if q>0 else .8));s.t+=.2 if q>0 else .8
        s.move([f'moyeu_{n}'],[E(q)*50,[0,0,0]],1.1,wait=.1)
        s.scr([(N(O(q)-E(q)*2.3),E(q))],'M2',5,'ph',30*q,26,190,kind='ph',label='Vis du servo',first=2.0,off=30,ghost=[f'moyeu_{n}'])
    s.end();return s
def ears2(F,s,dist=300):
    E=lambda q:np.array([q*.425,0,.905]);O=lambda q:np.array([51.3*q,7,259.2+DZ]);X=lambda q:np.array([.905*q,0,-.425])
    for q,n in((1,'d'),(-1,'g')):
        s.cam([25*q,10,268],150*q,20,dist-30,t=s.t+(.1 if q>0 else .8));s.t+=.2 if q>0 else .8
        s.move([f'oreille_{n}',f'insert_{n}'],[E(q)*50,[0,0,0]],1.1,wait=.1)
        s.scr([(N(O(q)+X(q)*x+E(q)*5+[0,5.7,0]),[0,1,0]) for x in(4.6,-6.6)],'M2',6,'h15',155*q,18,195,first=2.0,nxt=1.3,off=30)
    s.end();return s
T1=('Visser les moyeux d\'oreilles','Servos au centre. Chaque moyeu passe par le trou du crâne, s\'emmanche sur l\'axe et se bloque avec la vis du servo.')
T2=('Fixer les oreilles','L\'oreille souple s\'enfile sur le moyeu, puis 2 vis par l\'arrière. Tenon décalé : gauche et droite ne se confondent pas.')
