from _cm import *
from _logic import *
pr=lambda n:n>1 and all(n%d for d in range(2,n));n=lambda v:not v
yes_=lambda c:(_ for _ in ()).throw(AssertionError()) if not c else None
yes_(pr(2) and 2%2==0);E(1,2);yes_((-3)**2>4 and not -3>2);E(2,'x=-3');yes_(not 1**2>4);E(3,'no');yes_(5-3!=3-5);E(4,2,-2)
A=lambda p,q:imp(p,q);yes_(valid([A,lambda p,q:p],lambda p,q:q));E(5,'|valid');yes_(not valid([A,lambda p,q:q],lambda p,q:p));E(6,'not valid');yes_(valid([A,lambda p,q:n(q)],lambda p,q:n(p)));E(7,'|valid');yes_(not valid([A,lambda p,q:n(p)],lambda p,q:n(q)));E(8,'not valid')
yes_(valid([lambda p,q,r:imp(p,q),lambda p,q,r:imp(q,r)],lambda p,q,r:imp(p,r),R3));E(9,'valid');yes_(valid([lambda p,q:p or q,lambda p,q:n(p)],lambda p,q:q));E(10,'|valid')
yes(1,6%3==0 and 6%2==0,6);yes(2,-6<5 and 36>=25,'x=-6');yes(3,pr(2) and pr(3) and 5%2,'2+3=5');yes(4,abs(-1)!=-1,'x=-1');P(6,'valid');P(7,'not valid');P(8,'valid');P(9,'not valid');P(10,'valid')
assert not any('not' in PR[i][1] for i in(5,7,9))
yes(13,[pr(k) and not pr(k+2) for k in(7,3,5,8)]==[True,False,False,False],'n=7');yes(14,[((k*k)**.5!=k) for k in(-4,4,0,1)]==[True,False,False,False],'x=-4');P(15,'sim p');P(16,'none about p');P(17,'r');P(18,1);P(19,'Lee is not a cook');P(20,'Kim may');P(21,'the conclusion follows')
done(hand=(5,11,12),handE=(11,12,13,'W'))   # circles: by hand
