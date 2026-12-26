# Postulates and diagram reading: all solved by hand. Numbers and the picture of Ex 5 are checked here.
from math import tan,radians
assert 80+70==150<180
# transversal x=0; angle 1 (above n, right side) = 80 so n rises 10 deg; angle 2 (below m, right side) = 70 so m falls 20 deg
x=1.6/(tan(radians(10))+tan(radians(20))); assert 0<x<3.8   # they meet on the right, inside the picture
