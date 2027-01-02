from _cm import *
from _logic import *
I=range(-20,21);tr=lambda f:all(f(x) for x in I);w=lambda v:'true' if v else 'false'
E(2,'pto q is '+w(imp(2+2==5,7%2==0)));E(3,'pto q is '+w(imp(True,False)));assert eqv(imp,lambda p,q:imp(not q,not p)) and not eqv(imp,lambda p,q:imp(q,p)) and eqv(lambda p,q:imp(q,p),lambda p,q:imp(not p,not q))
assert not tr(lambda x:imp(x*x==9,x==3)) and tr(lambda x:imp(x*x!=9,x!=3));assert eqv(lambda p,q:imp(not p,q),lambda p,q:imp(not q,p));E(7,'sim qto p')
P(2,'If x>2, then x>5.',w(tr(lambda x:imp(x>2,x>5))).capitalize());P(3,'If xle2, then xle5',w(tr(lambda x:imp(x<=2,x<=5))));assert eqv(lambda p,q:imp(p,not q),lambda p,q:imp(q,not p));P(5,'qtosim p');P(6,'qtosim p');P(7,w(imp(False,False)));P(8,w(imp(True,False)));yes(11,tr(lambda x:(x%2==0)==((x+1)%2==1)),'yes')
P(12,w(imp(False,True)));P(13,'sim qtosim p');P(14,'sim qto p');P(15,'converse');P(16,'I did not run');P(17,'it snowed, school was open');P(18,'prizeto win')
yes(19,[tr(f) for f in(lambda x:imp(x==3,x+1==4),lambda x:imp(x*x==4,x==2),lambda x:imp(x>1,x>9),lambda x:imp(abs(x)==1,x==-1))]==[True,False,False,False],'x+1=4');P(20,'true');P(21,'If you do not pass, you did not study')
done(hand=(1,4,9,10),handE=(1,4,5,6,8,9,10,11,12,'W'))   # sentences: order and negation read by hand
