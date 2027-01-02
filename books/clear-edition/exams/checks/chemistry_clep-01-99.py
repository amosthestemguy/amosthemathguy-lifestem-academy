from chem import *
use('clep/01-99')
ck(34.97*.758+36.97*.242,'35.45');ck(.5*4*NA,'1.2e24');ck(.25*mm('CaCO3'),'25.0');r=(74.8/M['C'],25.2/M['H']);assert abs(r[1]/r[0]-4)<.03;ck(5,'5.0')
done()
