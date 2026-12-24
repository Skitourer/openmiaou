import re,sys
for n in sys.argv[1:]:
    t=open(n+'.drc.txt').read()
    for k in('unconnected_items','clearance','shorting_items','tracks_crossing','hole_clearance','copper_edge_clearance','solder_mask_bridge','starved_thermal'):
        L=re.findall(r'^\['+k+r'\][^\n]*\n(?:    [^\n]*\n)+',t,re.M)
        if L: print('==',n,k,len(L))
        for m in L[:14]: print('  ',' '.join(re.sub(r'Local override.*?\n|Rule:.*?\n|Severity.*?\n','',m).split())[len(k):230+len(k)])
