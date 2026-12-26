from _cm import *
from _logic import *
def tab(i,f):   # last column of the printed table in example i
    rows=[l for l in re.findall(r'((?:\\(?:tr|fa)\s*&\s*)+\\(?:tr|fa))\s*\\\\',EX[i-1][1])];got=['T' if l.split('&')[-1].strip()=='\\tr' else 'F' for l in rows]
    assert got==col(f).split(', ')[::1 if len(rows)==4 else 2],(i,got);sE.add(i)
tab(1,lambda p,q:p and not q);tab(2,lambda p,q:not(p or q));tab(3,lambda p,q:not p or q);assert eqv(lambda p,q:not p or q,imp);E(4,16);tab(5,lambda p,q:p or not p);assert taut(lambda p,q:not(p and not p));E(6,'a contradiction');tab(7,lambda p,q:imp(p and q,p))
assert not((True or False) and not True);E(8,'=fa');assert (False and True) or(True and not False);E(9,'=tr');E(10,f'{sum(p or not q for p,q in R2)}rows');E(11,sum(all(r) for r in R3));W('1 case')
P(1,col(lambda p,q:not p and q));P(2,col(lambda p,q:not p or not q));P(3,col(lambda p,q:not(p and q)));P(4,col(lambda p,q:p or(p and q)));P(5,col(lambda p,q:imp(q,p)));P(6,col(lambda p,q:imp(not p,q)));P(7,2**5);P(8,T1((not False and True) or False));P(9,T1(True and imp(True,False)));yes(10,taut(lambda p,q:not(p and not p)),'a tautology');P(11,'neither');assert col(lambda p,q:imp(p,not p))=='F, F, T, T';P(12,sum(any(r) for r in R3))
P(13,sum(not p and not q for p,q in R2));P(14,col(lambda p,q:p and q));P(15,'qveesim q');P(16,'qwedgesim q');P(17,'p is T, q is F'.replace(' ',''));yes(18,col(lambda p,q:not p and q)=='F, F, T, F','sim pwedge q');p,q=True,False;yes(19,[not p or q,p or q,not q,imp(q,p)]==[False,True,True,True],'sim pvee q');P(20,6);P(21,'sim(sim p)')
done()
