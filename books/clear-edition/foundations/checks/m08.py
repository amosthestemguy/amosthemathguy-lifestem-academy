from kit_789 import *
T = Topic('08', 'missions'); P = T.P
heli = lambda t: 3*t; ship = lambda t: 70-t/2
assert heli(20) == ship(20) == 60 and ship(25) == 57.5 and 60-25/2 == 47.5
P(1, 70, 20, 60); P(2, 35-20, '1:00'); P(3, 60/20, 60/20*60); P(4, 60/(60-35)*60); P(5, F(1, 2), .5*60); assert 70/.5 == 140 == 2*60+20; P(6, 'y=70-frac{1}{2}x', '2:20'); P(7, 25*1.852)
P(8, F(2, 4), 'yes'); assert F(5, 10) == F(2, 4); assert not 2 > 4+2 and 4 > 1+2; P(9, 'lighthouseisnot', 'boatis'); T.done()
