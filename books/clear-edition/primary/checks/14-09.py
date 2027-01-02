# pictures: \rtri draws the true sides; the square on the slant of the 3,4,5 triangle is turned by atan(4/3)=53.13 degrees; ladder, walk, rectangle and isosceles triangle drawn from the same numbers
from _ch13_15 import *
t=T('14-09'); h=lambda a,b:sqrt(a*a+b*b); s=lambda c,a:sqrt(c*c-a*a); R=lambda a,b,c:'yes' if a*a+b*b==c*c else 'no'
assert h(3,4)==5
t.E(1,h(6,8));t.E(2,h(5,12));t.E(3,s(15,9));t.E(4,s(25,7));t.E(5,R(8,15,17));t.E(6,R(5,6,8));t.E(7,s(5,3));t.E(8,h(9,12));t.E(9,h(24,10));t.E(10,s(13,5))
t.W(s(13,12))
for i,v in enumerate([5,s(20,12),h(9,12),h(8,15),s(10,6),s(26,10),R(6,8,10).title(),R(4,5,7).title(),s(13,5),h(40,30),h(8,6),s(17,8),s(25,24)*24,12*s(10,6)/2],1): t.P(i,v)
t.P(14,s(10,6));t.done()
