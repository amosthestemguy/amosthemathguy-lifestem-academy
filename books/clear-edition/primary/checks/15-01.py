# pictures: tallies \tal{2}{3}, {1}{4}, {3}{0}; bars are drawn at the values in the list; book pictures 3 and 5; circles 2 and a half
from _ch13_15 import *
from collections import Counter
t=T('15-01')
c=Counter('dog cat dog fish dog cat dog dog cat dog'.split())
t.E(1,13,9,15);t.E(2,c['dog'],c['cat'],c['fish']);t.E(3,12,20,8);t.E(4,25);t.E(5,7);t.E(6,'soccer',12-6);t.E(7,25+40+30+15);t.E(8,F(30,110),F(40,110));t.E(9,'18','20');t.E(10,F(12,40),30)
t.W(17+21+3)
a=Counter('ABACABAA'); assert (a['A'],a['B'],a['C'])==(5,2,1) and 23==4*5+3
for i,v in enumerate([14,4,'A 5, B 2, C 1',24,35,7,15,10+15+20+5,20-5,F(10,50),15,9/30*100,8,100-80],1): t.P(i,v)
t.P(7,'Wednesday');t.done()
