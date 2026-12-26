# pictures: \blockd draws the number of blocks in the list; tables read from the file
from _ch13_15 import *
t=T('15-02')
t.E(1,4,6,3,13,'tea');t.E(2,5,14);t.E(3,20-16);t.E(4,8,12+8+9+11);t.E(5,20,20,21,19,40);t.E(6,25-15,30-15,45)
assert 15+5==20 and 10+5==15 and 30+15==45
t.E(7,32-18-6);t.E(8,22,8,7,15);assert 20+8+15+7==50
t.E(9,F(15,50));t.E(10,F(20,28));t.W(30-15-(18-12))
for i,v in enumerate([13,6-2,F(4,13),5,20-8,12,F(4,30),24-13-9,60-35-10,7+9,40-22,40-15-(25-9)],1): t.P(i,v)
t.P(5,12-8,30);t.done()
