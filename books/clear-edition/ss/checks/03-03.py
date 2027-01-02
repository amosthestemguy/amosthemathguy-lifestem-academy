from _c0104 import *
from itertools import product
t=T('03-03'); P,E=t.P,t.E; im=lambda p,q:(not p) or q; tf=lambda b:'TF'[not b]; R=list(product([1,0],repeat=2))
prime=lambda n:n>1 and all(n%d for d in range(2,n))
t.hand([1,2,3,4,6,11,12,13],[1,2,3,4,5,8])  # language items read by hand
E(5,r'p\wedge q\text{ is '+tf(prime(7) and prime(8))+'}',r'p\vee q\text{ is '+tf(prime(7) or prime(8))+'}',r'\neg q\text{ is '+tf(not prime(8))+'}')
row=lambda f:' '.join(tf(f(*r)) for r in R)
E(7,row(lambda p,q:p and q),row(lambda p,q:p or q),row(im));tb=t.s[t.s.index(r'$p\Rightarrow q$\\\hline'):]
assert [x.split('&') for x in re.findall(r'[TF](?:&[TF]){4}',tb)[:4]]==[[tf(p),tf(q),tf(p and q),tf(p or q),tf(im(p,q))] for p,q in R]
E(8,r'\text{F is '+tf(im(1 or 0,0))+'}')
D=range(-50,51);assert all(im(n%10==0,n%5==0) and im(n%5!=0,n%10!=0) for n in D) and 15%5==0 and 15%10;E(9,r'\text{Converse:}','15')
assert all(im(x*x!=16,x!=4) for x in D) and (-4)**2==16;E(10,r'x^2\ne 16\Rightarrow x\ne 4')
val=lambda pre,c,n=2:all(im(all(f(*r) for f in pre),c(*r)) for r in product([1,0],repeat=n))
assert val([im,lambda p,q:p],lambda p,q:q) and not val([im,lambda p,q:q],lambda p,q:p)
assert val([lambda p,q,r:im(p,q),lambda p,q,r:im(q,r),lambda p,q,r:not r],lambda p,q,r:not p and not q,3);E(14,'It did not rain.')
s=[(a,b,c) for a,b,c in product([1,0],repeat=3) if a==(not b) and b==(not a and not c) and c==(not a)];assert s==[(1,0,0)];E(15,r'\text{So }A\text{ tells the truth.}')
t.W(2**3,1,7)
P(6,str(9%2==1 and prime(9)));P(7,str(9%2==1 or prime(9)));P(9,'$p$ is true and $q$ is false');assert [r for r in R if not im(*r)]==[(1,0)];P(10,str(bool(im(0 and 1,0))))
P(11,row(lambda p,q:(not p) or q).replace(' ',', '));P(12,'False');P(13,'True');assert val([im,lambda p,q:not q],lambda p,q:not p);P(14,'does not work');P(15,'Not valid');P(16,'Valid');P(17,str(bool([p for p,q in R if im(p,q) and not q][0])))
s=[r for r in product([1,0],repeat=3) if r[0]==(not r[1]) and r[1]==(not r[2]) and r[2]==(not r[0] and not r[1])];assert s==[(0,1,0)];P(18,'$Q$ only');t.done()
