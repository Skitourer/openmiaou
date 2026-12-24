import re
s=open('build/a16/rt14.py').read()
s=s.replace("lo=np.array([-72.,-74,35]);hi=np.array([72.,78,206])","lo=np.array([-72.,-72,225]);hi=np.array([72.,46,312])")
s=s.replace("SH=('bas','haut','joue_d','joue_g','trappe')","SH=('masque','crane')")
s=s.replace("if k in('roue_d','pneu_d','cabochon_d','roue_g','pneu_g','cabochon_g'):continue","if k in('cou','servo_tete'):continue")
a=s.index("for a in range(-14");b=s.index("# zone que touche");s=s[:a]+"""for a in range(-41,17,3):
    for k in('cou','servo_tete'):
        t=M[k].copy();t.apply_transform(trimesh.transformations.rotation_matrix(np.radians(-a),[1,0,0],[0,0,258.5]));mark(occ,t)
"""+s[b:]
s=s.replace("build/a16/list14.py","build/a16/listh.py").replace("build/a16/cab.json","build/a16/cabh.json")
exec(compile(s,'rth','exec'))
