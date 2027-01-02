from _cm import *
from itertools import combinations
L=lambda s:','.join(map(str,sorted(s)))
U=set(range(1,11));A={2,4,6,8,10};B=set(range(1,6))
E(1,L(A&B));E(2,L(A|B));E(3,L(U-A),L(U-B));E(4,L(A-B));E(5,L(U-(A|B)));E(6,L((U-A)&(U-B)));E(7,L(U-(A&B)));assert U-(A&B)==(U-A)|(U-B);E(8,L({1,2}|({2,3}&{3,4})))
S=[set(c) for k in range(4) for c in combinations((1,2,3),k)];V={1,2,3};al=lambda f:all(f(a,b) for a in S for b in S)
assert al(lambda a,b:(a&b==a)==(a<=b)) and al(lambda a,b:not a&(V-a));E(11,'AsubseteqB');E(12,"AcapA'=varnothing")
P(1,L({1,2,3,4}&{3,4,5}));P(2,L({1,2,3,4}|{3,4,5}));P(3,L(set(range(1,9))-{1,4,8}));P(4,'varnothing')
U=set(range(1,13));A={3,6,9,12};B={1,2,3,4,6,12};C={10,11,12}
P(5,L(A&B));P(6,L(A|C));P(7,L(U-B));P(8,L(A-B));P(9,L(U-(A|B)));P(10,L(A&B&C));P(11,L((A&C)|B));P(12,len((U-A)|(U-B)))
yes(13,al(lambda a,b:V-(a&b)==(V-a)|(V-b)),"A'cupB'");P(14,"AcapB'");yes(15,al(lambda a,b:(a|b==b)==(a<=b)),'AsubseteqB');P(16,'varnothing');P(17,'A');P(18,min(n for n in range(1,99) if n%4==n%6==0));P(19,"T'capJ'");P(20,'U');P(21,'neither')
done(handE=(9,10,'W'))   # shading read by hand; world: S and N and not L
