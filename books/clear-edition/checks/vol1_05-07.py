from vol1_ch5_ch6_helper import *
from math import sqrt
bt=lambda n:(isqrt(n),isqrt(n)+1)
near=lambda n,p:rnd(F(sqrt(n)),p)
E=[sq(25),sq(81),sq(196),sq(0),-sq(25),'not a real number',sq(Fr(49,100)),sq('.64'),sq('.0004'),bt(58),near(58,'.1'),bt(90),near(20,'1'),near(45,'1'),sq(36+64),sq(36)+sq(64),sq(100-36),3*sq(49)-2,13]
P=[sq(144),sq(225),-sq(81),'not a real number',sq(Fr(1,9)),sq(Fr(25,64)),sq('.49'),sq('2.25'),bt(130),near(40,'1'),near(50,'.1'),sq(9+16),sq(9)+sq(16),sq(9)*sq(16),5*sq(4)-3,21]
check('05-07',E,P)
