from _cm import *
from _logic import *
n=lambda v:not v;p,q=True,False
P(1,'12 is a prime');yes(2,[p and n(q),p and q,n(p) or q,imp(p,q)]==[1,0,0,0],'pwedgesim q');P(3,'Some cars are not fast');P(4,'No rivers');P(5,sum(a or b for a,b in R2));P(6,8);P(7,'pveesim p');P(8,'p is true, q is false');P(9,'If it is red, then it is a rose');yes(10,eqv(imp,lambda a,b:imp(n(b),n(a))),'sim qtosim p');P(11,'sim ptosim q');P(12,'If I do not win, then I did not train');yes(13,eqv(lambda a,b:n(a and b),lambda a,b:n(a) or n(b)),'sim pveesim q');P(14,'It is cold and I do not wear')
yes(15,all(n(x>=2 and x<9)==(x<2 or x>=9) for x in range(-5,20)),'x<2 or xge9');yes(16,20%5==0 and 20%2==0,20);yes(17,(-4)**2==16,-4);yes(18,valid([imp,lambda a,b:n(b)],lambda a,b:n(a)),'p is false');yes(19,n(valid([imp,lambda a,b:b],lambda a,b:a)),'not valid: it uses the converse');P(20,'Lin is not a pilot')
done(exam=True)
