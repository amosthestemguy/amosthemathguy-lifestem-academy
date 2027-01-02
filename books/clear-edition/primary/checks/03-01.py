from _c14 import *
t=T('03-01');E,P=t.E,t.P
# pictures: 3 groups of 5; 4 bicycles; 5 boats; arrays 3x6, 6x3; 10 eggs in rows of 5; 4 jumps of 3; 3 bars of 8; practice 4 groups of 3, array 3x7
for i,v in enumerate((3*5,4*2,5*3,4*6,3*6,6*3,2*5,7*10,4*3,3*8,4*200),1):E(i,v)
t.W(6*4)
for i,v in enumerate((4*3,3*7,4*5,2*9,5*6,3,6*4,5*8,4*5,6*3,7*100),1):P(i,v)
assert 3*7==7*3;P(12,'Bola',3*5-2*6,3*5,2*6);t.done()
