# pictures, names and proofs (checked by eye): ex 1, 2, 6, 8 (protractor drawn to scale), 13, 14, 15; practice 1, 2, 13
from _g11 import *
D=['N','NE','E','SE','S','SW','W','NW']
def turn(d,a): return D[(D.index(d)+a//45)%8]        # clockwise is positive
full={'N':'north','S':'south','E':'east','W':'west','NE':'northeast'}
t=T('topics/11-01'); t.ex(1);t.ex(2); t.ex(3,360*3//4); t.ex(4,(3-0)*360//12); t.ex(5,(7-2)*30)
t.ex(6,str((12+3)%12),str((12-3)%12)); assert [kind(a) for a in(65,140,200)]==['acute','obtuse','reflex']; t.ex(7,'Acute','Obtuse','Reflex'); t.ex(8,65,180-65)
t.ex(9,full[turn('N',90)]); t.ex(10,full[turn('NE',135)]); t.ex(11,90-62,180-62); x=solve(lambda x:x+2*x-90); t.ex(12,x,2*x); t.ex(13,3+2); t.ex(14);t.ex(15)
t.world(full[turn(turn('E',45),-90)])
t.ans(['vertical','parallel',360//90,kind(125),kind(310),sorted([95,45,180,12]),90-48,180-75,20*6,(7-3)*30,full[turn('W',90)],full[turn('E',270)],'right',2*(3+2),full[turn('SW',135)],solve(lambda a:180-a-4*(90-a))])
