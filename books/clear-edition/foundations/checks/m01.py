# picture: left panel 0.5 cm per km, right panel 0.015 cm per km; Moon at 384400*0.015 cm = 57.66 m
from _ch00_01 import *
E,B,A,I,M=8849,828,11000,400,384400
assert rnd(F(M)*F('0.015')/100,1)==58 and fac(400)=={2:4,5:2} and sq(400) and 10*B<E and words(400000)=='four hundred thousand'
h=M//100
pr('missions/01',[[rnd(E,1000),rnd(E,100)],E-B,A-E,E-10*B,[I//100,I*1000],[16*7,24*60//16],[400,2,4,5,2,400,isqrt(400)],[lcm(90,120)//60,lcm(90,120)],[h,rnd(h,10),rnd(h,10)//24]])
assert '400000 m, '+words(400000) in clean(answers('missions/01')[4][1])
