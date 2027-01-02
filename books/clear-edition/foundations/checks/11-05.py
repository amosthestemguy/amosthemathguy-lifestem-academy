# pictures, names and proofs (checked by eye): ex 1, 2, 3; practice 1 to 4 (properties of the shapes, see the table)
from _g11 import *
t=T('topics/11-05'); t.ex(1);t.ex(2);t.ex(3); t.ex(4,180-65,65); t.ex(5,180-72); t.ex(6,100,360-70-200); y=solve(lambda y:5*y+30-180); t.ex(7,y,3*y+10,2*y+20)
t.ex(8,4*7,180-70,35); t.ex(9,13); mid=lambda p,q:(F(p[0]+q[0],2),F(p[1]+q[1],2)); assert mid((1,1),(6,5))==mid((5,2),(2,4))==(F(7,2),3); t.ex(10,F(7,2),3); t.ex(11,180-112,180-75)
t.world(F(360-90-50,2)); x=solve(lambda x:5*x-20-3*x-40); a=5*x-20; r=F(180,4); assert mid((0,0),(5,4))==mid((4,1),(1,3))
t.ans(['trapezoid','rectangle and square','Yes','rhombus, square, kite',[180-48,48,180-48],4*6.5,2*(8+5),360-240-50,32,[r,3*r,r,3*r],F(360-140,2),[x,a,180-a,a,180-a],[180-80,180-95],mid((0,0),(5,4)),'rectangle'])
