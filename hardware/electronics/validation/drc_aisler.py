"""Règles AISLER 4 couches ENIG (relevé 2026-12-23) appliquées aux cartes. usage : drc_aisler.py <dossier des .kicad_pcb>"""
import sys,os,json,shutil,tempfile,re,collections,pcbnew
R=dict(min_clearance=.125,min_track_width=.125,min_copper_edge_clearance=.3,min_through_hole_diameter=.25,min_via_annular_width=.1,min_hole_to_hole=.3,min_hole_clearance=.25,min_text_height=.8,min_text_thickness=.08,min_via_diameter=.45)
for n in('arriere','avant','tete','reglette','charge','dock'):
    d=tempfile.mkdtemp(); shutil.copy(os.path.join(sys.argv[1],n+'.kicad_pcb'),d); p=os.path.join(d,n)
    json.dump({'board':{'design_settings':{'rules':R}},'meta':{'filename':n+'.kicad_pro','version':1},'net_settings':{'classes':[dict(name='Default',clearance=.125,track_width=.2,via_diameter=.6,via_drill=.3,wire_width=6,bus_width=12,line_style=0,diff_pair_gap=.25,diff_pair_via_gap=.25,diff_pair_width=.2,microvia_diameter=.3,microvia_drill=.1,pcb_color='rgba(0,0,0,0)',schematic_color='rgba(0,0,0,0)')],'meta':{'version':3}}},open(p+'.kicad_pro','w'))
    b=pcbnew.LoadBoard(p+'.kicad_pcb'); pcbnew.WriteDRCReport(b,p+'.txt',pcbnew.EDA_UNITS_MILLIMETRES,True); t=open(p+'.txt').read()
    c=collections.Counter(re.findall(r'^\[(\w+)\]',t,re.M)); c.pop('lib_footprint_issues',0)
    print(n,b.GetCopperLayerCount(),'couches',dict(c),re.search(r'Found (\d+) unconnected',t)[0])
    for k in('clearance','hole_clearance','copper_edge_clearance','drill_out_of_range','hole_to_hole','courtyards_overlap','starved_thermal'):
        for m in list(re.finditer(r'^\['+k+r'\][^\n]*\n(?:    [^\n]*\n)+',t,re.M))[:3]: print('   ',' '.join(m[0].split())[:260])
