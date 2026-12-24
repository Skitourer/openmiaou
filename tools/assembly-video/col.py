import re,glob,json
C={}
for d in('build/ch5','build/stand4'):
    for f in glob.glob(d+'/*.part.txt'):
        m=re.search(r'^  color "(#\w+)"',open(f).read(),re.M)
        if m:C[f.split('/')[-1][:-9]]=m[1]
sv=C['servo'];
for k in('servo_cou','servo_tete','servo_queue','servo_bascule','servo_patte'):C[k]='#5d6470'
C['servo_oreille']='#5d6470';C['masque']=C['crane']=C['tete'];C['coque_avant']=C['coque_arriere']=C['coque_socle'];C['insert']=C['oreille_insert']
C['bas']=C['haut']=C['trappe']=C['corps'];C['bout']=C['queue']
json.dump(C,open('build/film/colors.json','w'))
