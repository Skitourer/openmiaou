python3 regl.py|tail -1; python3 route.py reglette 5V In1.Cu,In2.Cu 2>/dev/null | grep -v swig; sed -i 's/(clearance 170)/(clearance 200)/' reglette.dsn; sh fr.sh reglette 100 40; python3 post.py reglette --stitch 2>&1 | grep -v swig
python3 - <<'P'
import re
t=open('reglette.drc.txt').read()
for m in re.finditer(r'\[unconnected_items\].*?\n.*?\n\s+@\((.*?)\): (.*?)\n\s+@\((.*?)\): (.*?)\n',t): print(m.groups())
P
