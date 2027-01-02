from _cm import *
from _logic import *
n=lambda v:not v;I=[x/2 for x in range(-20,21)]
def rows(i,*fs):
    g=[[c.strip()=='\\tr' for c in l.split('&')] for l in re.findall(r'((?:\\(?:tr|fa)\s*&\s*)+\\(?:tr|fa))\s*\\\\',EX[i-1][1])]
    assert g==[[p,q]+[bool(f(p,q)) for f in fs] for p,q in R2],i;sE.add(i)
rows(1,lambda p,q:n(p and q),lambda p,q:n(p) or n(q));rows(2,imp,lambda p,q:imp(q,p));assert eqv(lambda p,q:n(p and q),lambda p,q:n(p) or n(q)) and not eqv(imp,lambda p,q:imp(q,p));assert not eqv(lambda p,q:n(p) and q,lambda p,q:n(p and q));E(3,'no')
assert eqv(lambda p,q:n(p or q),lambda p,q:n(p) and n(q)) and eqv(lambda p,q:n(imp(p,q)),lambda p,q:p and n(q)) and eqv(imp,lambda p,q:n(p) or q)
assert all(n(x>2 and x<=7)==(x<=2 or x>7) for x in I);E(6,'xle2','x>7');E(7,'xge0','yne5');assert eqv(lambda p,q:n(p and n(q)),lambda p,q:n(p) or q);E(12,'sim pvee q')
def eq(i,f,g,s):yes(i,eqv(f,g),s)
eq(1,lambda p,q:n(p and q),lambda p,q:n(p) or n(q),'sim pveesim q');eq(2,lambda p,q:n(p or n(q)),lambda p,q:n(p) and q,'sim pwedge q');eq(3,lambda p,q:n(n(p) or q),lambda p,q:p and n(q),'pwedgesim q')
yes(6,all(n(x>=1 and x<6)==(x<1 or x>=6) for x in I),'x<1 or xge6');P(7,'xne0 and yne0');P(10,'yes');yes(11,not eqv(lambda p,q:n(p or q),lambda p,q:n(p) or n(q)),'no');eq(12,imp,lambda p,q:n(p) or q,'yes')
eq(13,lambda p,q:n(p or q),lambda p,q:n(p) and n(q),'sim pwedgesim q');eq(14,lambda p,q:n(imp(p,q)),lambda p,q:p and n(q),'pwedgesim q');eq(15,lambda p,q:imp(n(p),q),lambda p,q:p or q,'pvee q');yes(16,all(n(x>3 or x<-3)==(-3<=x<=3) for x in I),'-3le xle3');P(17,'If I am not happy, I do not eat');P(18,'Ana does not sing or Ben does not play');P(19,'every row');P(20,'sim p');eq(21,lambda p,q:p or(p and q),lambda p,q:p,'p')
done(hand=(4,5,8,9),handE=(4,5,8,9,10,11,'W'))   # the same laws, in sentences
