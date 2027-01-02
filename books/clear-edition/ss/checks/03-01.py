from _c0104 import *
from itertools import combinations
t=T('03-01'); P,E=t.P,t.E; S=lambda s:r'\{'+','.join(map(str,sorted(s)))+r'\}'; norm=lambda z:z.replace('\n','')
E(1,S(x for x in range(1,15) if x%3==0),4);E(2,S(2*x+1 for x in(1,2,3,4)));t.hand([3])  # 0, 1 and 1 elements
U=set(range(1,11));A={1,2,3,4,6};B={2,4,6,8,10};E(4,S(A&B),S(A|B),S(U-A));assert U-A-B=={5,7,9} and A-B=={1,3} and B-A=={8,10};E(5,S(U-(A|B)),S(A-B))
pr={n for n in range(2,12) if all(n%d for d in range(2,n))};E(6,S(pr),S(pr&set(range(1,10,2))));E(7,8);assert sum(1 for k in range(4) for _ in combinations('pqr',k))==8==2**3 and t.ex[6][1].count(r'\{')==7
E(8,[n for n in range(20) if 2**n==32][0]);E(9,28-9,24-9,50-(28+24-9));E(10,30+22-45);x=symbols('x');v=solve(4*x+18+8-70)[0];E(11,v,4*v);E(12,60-22+30-13);t.W(30,120+85-30,120-30)
P(1,S(d for d in range(1,19) if 18%d==0));P(2,S(3*x-2 for x in(1,2,3,4)));P(3,'Both are true')
U=set(range(1,10));A={2,3,5,7};B={1,3,5,9};P(4,S(A&B));P(5,S(A|B));P(6,S(U-A));P(7,S(U-A-B));P(8,S(A-B));P(9,r'\emptyset,\{a\},\{b\},\{a,b\}')
P(10,2**6);P(11,[n for n in range(20) if 2**n==128][0]);P(12,15+11-6);P(13,18+12-24);P(14,40-(25+18-8));P(15,20+19-(36-4));P(16,80-12-38);P(17,50-20+24-10);v=solve(3*x+27+3-90)[0];P(18,3*v);t.hand([],[19]);t.done()
