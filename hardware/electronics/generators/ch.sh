python3 charge.py >/dev/null 2>&1; python3 d0.py charge0.kicad_pcb 2>&1 | grep -E "touche|Error";python3 col.py charge0.kicad_pcb 2>/dev/null
python3 route.py charge NONE In1.Cu 2>/dev/null | grep -v swig; sh fr.sh charge 110 12; python3 post.py charge --stitch 2>&1 | grep -v swig
python3 fin_c.py charge 2>&1 | grep -v swig; python3 drc.py charge | tail -1; python3 rep.py charge | cut -c1-230; python3 sch.py charge 2>&1 | tail -1
