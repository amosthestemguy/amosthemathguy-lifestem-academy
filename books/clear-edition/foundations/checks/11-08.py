# pictures, names and proofs (checked by eye): all constructions (ex 1 to 5); arcs are drawn from their true centers and widths
from _g11 import *
t=T('topics/11-08'); [t.ex(i) for i in range(1,6)]; assert sqrt(5**2-4**2)==3; assert 60+(90-60)/2==75 and 90+90/2==135; t.ex(6)
assert 6*6+8*8==10*10; t.ex(7,5); assert abs(2*degrees(atan(3.66/11))-37)<.5; t.world(F(37,2)); assert 25+144==169
t.ans([F(7,2),80//2,60,60//2,90,60,60,F(45,2),[90,60,150],30,'all three corners',F(13,2),64//2])
