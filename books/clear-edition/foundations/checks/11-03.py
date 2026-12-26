# pictures, names and proofs (checked by eye): letters a to h are 1 to 8 of the picture (top left, top right, bottom left, bottom right at each crossing)
from _g11 import *
t=T('topics/11-03'); big={'a','d','e','h'}                       # angles on the a side; the rest are the supplements
def ang(known,v,want): return v if (known in big)==(want in big) else 180-v
t.ex(1,65); t.ex(2,solve(lambda x:x+15-70)); t.ex(3,52); t.ex(4,solve(lambda x:3*x-72)); t.ex(5,180-110)
x=solve(lambda x:2*x+10+3*x-20-180); t.ex(6,x,2*x+10,3*x-20); t.ex(7,ang('a',115,'d'),ang('a',115,'f')); t.ex(8,180-50-60)
E=lambda a:(cos(radians(a)),sin(radians(a))); u,v=E(145),E(230); t.ex(9,35+50); assert abs(degrees(acos(u[0]*v[0]+u[1]*v[1]))-85)<1e-9
t.world(180-72); x=solve(lambda x:2*x+40-180); y=solve(lambda x:5*x+30-180); z=solve(lambda x:4*x-10-2*x-30); assert 4*z-10==2*z+30; p=F(180,5)
t.ans(['f','f','f',ang('b',48,'f'),ang('d',115,'e'),ang('c',75,'e'),solve(lambda x:2*x-84),solve(lambda x:x+15-70),[x,x+40],[3*y+5,2*y+25],[z,4*z-10],[p,4*p,p,4*p],58,90])
