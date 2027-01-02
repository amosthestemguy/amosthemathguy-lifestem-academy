# pictures: \cubes 4x3x2, 5x2x3, 3x3x3, 4x2x2; \cuboid edges in true ratio; fish tank water drawn to 15 of 30
from _ch13_15 import *
t=T('13-08'); f=lambda *a:F(1) if not a else F(str(a[0]))*f(*a[1:])
assert f(4,3,2)==24
t.E(1,f(5,2,3));t.E(2,27);t.E(3,f(5,4,3));t.E(4,216);t.E(5,f(10,4,2.5));t.E(6,240/48);t.E(7,1);t.E(8,f(2,1.5,1)*1000);t.E(9,3.5,2400);t.E(10,f(50,40,30)/2000);t.E(11,f(5,4,3))
assert f(10,8,6)/8==60; t.W(12*1000/400)
for i,v in enumerate([16,36,120,64,125,90/15,2,4000,f(30,20,10)/1000,f(1.2,.5,.5)*1000,f(40,30,20)/f(10,5,20),f(20,.5,1.5),3000/1000/2,60*30*2],1): t.P(i,v)
assert (40//10)*(30//5)*(20//20)==24; t.done()
