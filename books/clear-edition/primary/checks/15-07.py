# pictures: bags show the balls in their colour lists (counted below); number cubes 1 to 6 with 2, 4, 6 ringed; cards 1 to 20 with multiples of 5 coloured; spinner has 6 equal parts, blue at 0, 2, 5
from _ch13_15 import *
t=T('15-07'); D=range(1,7); P=lambda S,f:F(sum(map(f,S)),len(S))
B=[b.split(',') for b in re.findall(r'\\bag(?:\[\d\])?\{([^}]+)\}',t.t) if ',' in b]; C=lambda b,k:F(sum(x.startswith(k) for x in b),len(b))
assert C(B[0],'rose')==F(3,4) and len(B)==4
t.E(1,0,1,F(1,2));t.E(2,C(B[1],'sky'));t.E(3,C(B[2],'leaf'),0);t.E(4,F(1,6),P(D,lambda x:x%2==0));t.E(5,P(D,lambda x:x>4));t.E(6,P('BANANA',lambda x:x=='A'));t.E(7,P(range(1,21),lambda x:x%5==0));t.E(8,1-F(3,8));t.E(9,30*F(2,5));t.E(10,60/6)
t.W(F(4,12),F(10,12))
for i,v in enumerate(['(a) impossible (b) certain (c) in between',C(B[3],'rose'),F(5,12),P(D,lambda x:x%2),P(D,lambda x:x<3),P(D,lambda x:x in(2,3,5)),P('SCHOOL',lambda x:x=='O'),F(3,6),P(range(1,31),lambda x:x%6==0),1-F(2,9),24*F(3,8),40,6*3-6,7-5],1): t.P(i,v)
t.P(2,C(B[3],'sky'));t.done()
