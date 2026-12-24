import json,sys
f=json.load(open(sys.argv[1]));t=0;o=[]
for s in f['steps']:
    c=[]
    A=s['act']
    if A:
        c+= [A[0]['t0']+.62*(A[0]['t1']-A[0]['t0'])]
        if len(A)>2:c+=[A[-1]['t0']+.62*(A[-1]['t1']-A[-1]['t0'])]
    for m in s['marks']:c.append((m['t0']+m['t1'])/2)
    for m in s['moves'][:3]:c.append(m['t0']+.75*(m['t1']-m['t0']))
    c=sorted(c);k=[]
    for x in c:
        if not k or x-k[-1]>.9:k.append(x)
    o+=[round(t+x,2) for x in k];t+=s['dur']
print(','.join(map(str,o)))
