# réglette 2 x 18 entre les deux moitiés de la carte maison : (rangée A, rangée C)
COL=[('M1_RX','M1_TX'),('GND','BTN'),('VBAT','V_SW'),('GND','V_SW'),('V_MOT','V_MOT'),('V_MOT','V_MOT'),('V_MOT','V_MOT'),('VUSB','VDOCK'),('VBUS_S','GND'),('GND','MOVE'),('BUS','ROUES'),('GND','TOUCH'),('3V3','5V'),('SDA','LED'),('SCL','NTC'),('TOF_LP','GND'),('GND','M2_RX'),('GND','M2_TX')]
def h1nets(b,f,ya,cx=50):
    d={}
    for p in f.Pads():
        q=p.GetPosition(); i=round((q.x/1e6-cx+21.59)/2.54); n=COL[i][0 if abs(q.y/1e6-ya)<.5 else 1]; p.SetNet(b.net(n)); d[p.GetNumber()]=n
    return d
