import json,numpy as np
C=[(s['id'],np.array(s['p']),np.array(s['d']),s['size'],s['len'],'I' if s['kind']=='insert' else 'V') for s in json.load(open('build/a16/screws.json'))]
for y,z in((0,48),(19.05,81),(-19.05,81)):
    C.append((f'cabochon {y}',np.array([97.,y,z]),np.array([-1.,0,0]),'M3',10,'V'))
for n,q in((1,'d'),(-1,'g')):pass
