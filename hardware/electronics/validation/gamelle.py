"""Carte de la gamelle : 5 V sur les broches selon l'aimant, le robot, l'eau et une panne. Calcul en courant continu.
Eau = trois résistances (5V-DET, DET-masse, 5V-masse). Seuils TPS2552 : marche assurée sous 0,66 V, arrêt assuré au-dessus de 1,1 V."""
import itertools
RP,R4,RD,VIL,VIH=15e3,100,1e3,.66,1.1
W=[10**(e/8) for e in range(8,49)]+[1e12]           # 10 ohm à 1 Mohm, puis sec
F=['aucune','K1 et K2 collés','K3 collé','U1 percé','chargeur toujours à 5 V','R3 coupée']
def en(v,k3,rob,wd,out,w5):                          # tension sur EN, 5V_OUT à out volts
    if not k3: return v
    g=1/wd+(1/RD if rob else 0); s=1/(RP+R4)
    return (v*s+out/w5)/(s+g+1/w5)*1.0 + 0           # nœud DET ; EN en est à 100 ohm
def state(mag,rob,f,wd,w5,v=5.0):
    vin=v if (mag or f in('K1 et K2 collés','chargeur toujours à 5 V')) else 0
    if not vin: return 0
    if f=='U1 percé': return vin
    k3=mag or f=='K3 collé'
    if f=='R3 coupée' : return vin if k3 else None   # EN flottante : indéterminé
    e=en(vin,k3,rob,wd,0,w5)                          # sortie encore à 0 : l'état de départ
    return vin if e<VIH else 0                        # pessimiste : tout ce qui n'est pas un arrêt assuré compte comme marche
print('%-26s %-9s %-7s %s'%('panne','aimant','robot','5 V possible si l’eau autour de la broche de détection fait'))
bad=0
for f,mag,rob in itertools.product(F,(0,1),(0,1)):
    if rob and not mag: continue
    r=[(1/(1/wd+1/w5),state(mag,rob,f,wd,w5)) for wd in W for w5 in W]
    on=[wd for wd,s in r if s!=0]
    t='jamais' if not on else 'toujours' if len(on)==len(r) else 'sous %.1f kohm'%(max(on)/1e3)
    print('%-26s %-9s %-7s %s'%(f,'oui' if mag else 'non','oui' if rob else 'non',t))
    if not mag and on and f!='R3 coupée': bad+=1
for v in(4.5,5,5.5):
    e=en(v,1,1,1e12,0,1e12)+R4*(v-en(v,1,1,1e12,0,1e12))/(RP+R4); print('robot posé, entrée %.1f V : EN = %.2f V (doit rester sous 0,66)'%(v,e)); bad+=e>VIL
print('limite de courant (20 kohm, notice) : 1200 à 1375 mA'); print('à traiter :',bad)
