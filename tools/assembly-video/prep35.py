import sys,json,re,numpy as np,os
src,out,bod=sys.argv[1:4]
sys.path.insert(0,'build/a16')
import pos
pos.B.clear()
for l in open(bod):
    m=re.match(r'"([^"]+)": about x (\S+?)\.\.(\S+), y (\S+?)\.\.(\S+), z (\S+?)\.\.(\S+) mm',l)
    if m:pos.B[m[1]]=np.array([float(q) for q in m.groups()[1:]]).reshape(3,2).T
P=pos.all_(src)
s=open('build/f35/prep.py').read()
s=s.replace("sys.path.insert(0,'build/a7')\nfrom pos import *\nfrom pos import load as pload\n","")
a=s.index("names=[");b=s.index("man={}");s=s[:a]+s[b:]
s=s.replace("for a,b,m in J:\n    t=pload(src,a,m)","for b,t in P.items():")
exec(compile(s,'prep','exec'))
