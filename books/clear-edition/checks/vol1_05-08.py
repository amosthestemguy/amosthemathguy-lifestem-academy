from vol1_ch5_ch6_helper import *
from math import sqrt
h=lambda a,b:sq(a*a+b*b)
l=lambda c,a:sq(c*c-a*a)
t=lambda x:rnd(F(sqrt(x)),'.1')
yn=lambda a,b,c:'Yes' if F(a)**2+F(b)**2==F(c)**2 else 'No'
E=[h(3,4),h(5,12),h(9,12),t(1+4),l(13,5),l(10,6),l(17,15),l(25,7),yn(7,24,25),yn(5,6,8),yn(9,40,41),t(25+25),l(13,5),h(24,32)]
P=[h(6,8),h(8,15),h(20,21),t(4+9),l(5,3),l(26,10),l(15,12),l(41,40),yn(10,24,26),yn(4,5,6),yn('1.5',2,'2.5'),t(9+9),h(8,6),l(26,10)]
check('05-08',E,P)
