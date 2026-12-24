import pcbnew,sys,re,collections
n=sys.argv[1];b=pcbnew.LoadBoard(n+'.kicad_pcb'); pcbnew.WriteDRCReport(b,n+'.drc.txt',pcbnew.EDA_UNITS_MILLIMETRES,True); t=open(n+'.drc.txt').read(); print(n,collections.Counter(re.findall(r'^\[(\w+)\]',t,re.M)))
