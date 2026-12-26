# pictures: \venn prints the four numbers in its arguments (checked: each adds to its total); coin and cube table 2 by 6; tree of two tosses; spinners in 2 and 3 equal parts
from _ch13_15 import *
from itertools import product
t=T('15-08')
V=[tuple(map(int,x)) for x in re.findall(r'\\venn(?:\[[\d.]+\])?\{[A-Za-z]+\}\{[A-Za-z]+\}\{(\d+)\}\{(\d+)\}\{(\d+)\}\{(\d+)\}',t.t)]
assert [sum(v) for v in V]==[14,20,20,30,40,25]
t.E(1,7+4,4,3);t.E(2,6,20);t.E(3,30-(18+12-5));t.E(4,25+28-40);t.E(5,5,2,7);t.E(6,F(2,6));t.E(7,12,F(1,12));t.E(8,F(1,4));t.E(9,F(9,25));t.E(10,F(1,36))
t.W(17,12,44,50-32-27+15)
D=range(1,7);s7=sum(a+b==7 for a,b in product(D,D))
for i,v in enumerate([11,9+5,35-(20+17-8),12,45+30-60,22+18-(50-16),F(2,6),F(7,12),F(1,2)*F(1,2),2**3,F(1,8),F(9,16),F(1,2)*F(1,3),F(s7,36)],1): t.P(i,v)
t.P(1,9,25);t.P(14,s7);t.done()
