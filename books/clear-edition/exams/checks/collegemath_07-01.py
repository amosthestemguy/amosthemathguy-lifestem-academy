from _cm import *
from itertools import combinations
pr=lambda n:n>1 and all(n%d for d in range(2,n));sub=lambda s:[set(c) for k in range(len(s)+1) for c in combinations(sorted(s),k)]
L=lambda s:'{'.replace('{','')+','.join(map(str,sorted(s)))
E(1,L(range(5)),5);E(2,L({p for p in range(2,61) if 60%p==0 and pr(p)}));assert {3,1,2}=={1,2,3,3};E(3,'yes');assert {2,4}<={1,2,3,4} and not {4,5}<={1,2,3,4};E(5,'AsubseteqB','Cnotsubseteq B');assert set()<={7,8};E(6,'yes');E(7,len(sub('abc')));E(8,len(sub('abcdef')));E(9,len(sub('abcde'))-1);E(10,16);E(11,'yes');E(12,'A=B');W(2**7,2**7-1)
P(1,L(range(-3,2)));P(2,L({d for d in range(1,19) if 18%d==0}));P(3,len(set('banana')));P(4,'yes');P(5,'yes');P(6,'no');P(7,len(sub('pq')));P(8,len(sub('abcdefgh')));P(9,len(sub('abcd'))-1);P(10,round(log(128,2)));P(11,sum(len(s)==2 for s in sub('abcd')));P(12,'no')
P(13,'4in A');P(14,'odd multiples of 4');yes(15,not {1,2}&{3,4},'[1,2],[3,4]');P(16,'varnothing');P(17,2**9-1);yes(18,[p for p in range(10) if pr(p)]==[2,3,5,7],'primes less than 10');P(19,'A=B');P(20,2);P(21,'varnothing=')
done(handE=(4,))
