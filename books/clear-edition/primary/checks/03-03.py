from _c14 import *
t=T('03-03');E,P=t.E,t.P
# areas, bars and columns are written by code; 3 sets of 2 tens 4 ones; 9 buses
d=lambda v:'&'.join(str(v))
E(1,3*20,3*4,3*24);E(2,7*40,7*6,7*46);E(3,d(32*3));E(4,d(46*7));E(5,d(58*4));E(6,d(238*4));E(7,'1&5&3&0');assert 306*5==1530;E(8,200*4,238*4);E(9,d(125*6),125*6);E(10,d(48*9),48*9);E(11,(135-85)*8);assert 135*8-85*8==400;t.W(163*4)
for i,v in enumerate((35*4,36*5,21*4,27*5,64*8,93*6,123*3,216*4,408*7,659*9,34*6,875*4),1):P(i,v)
D=[k for k in range(10) if (106+10*k)*5==780];assert D==[5];P(13,5);P(14,6*(145+95));t.done()
