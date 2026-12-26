from vol2_ch11_13_helper import *
from itertools import permutations
from math import comb,perm
E,P,done=load('13-108')
new=[4, 14, 18, 22]; E0=E  # numbers of the added examples
def E(n,*v):  # n counts the first examples only
    for i in new: n+=(n>=i)
    E0(n,*v)
def A4(i,*v): E0(new[i-1],*v)  # the i-th added example
f=factorial; arr=lambda w:len(set(permutations(w)))
def multi(w): r=f(len(w)); [r:=r/f(w.count(c)) for c in set(w)]; return r
E(1,3*2); E(2,26**2*10**3); E(3,'=%d'%perm(10,3)); E(4,'=%s'%f(5)); E(5,'=%s'%(f(7)/f(5))); E(6,'=%s'%(f(4)/f(0))); E(7,'=%d'%perm(5,2)); E(8,'=%d'%perm(8,3)); E(9,'=%d'%perm(6,6))
E(10,'=%d'%comb(6,2)); E(11,'=%d'%comb(8,3)); E(12,'=%d'%comb(10,4)); E(13,'=%d'%perm(9,2)); E(14,'=%d'%comb(9,2)); E(15,'=%d'%comb(7,3)); E(16,'=%d'%arr('BOOK')); E(17,'=%d'%arr('LEVEL')); E(18,'=%s'%multi('MISSISSIPPI')); assert multi('LEVEL')==arr('LEVEL')
P(1,30); P(2,26*100); P(3,perm(10,4)); P(4,f(6)); P(5,f(9)/f(7)); P(6,perm(6,3)); P(7,perm(10,2)); P(8,comb(5,2)); P(9,comb(9,4)); P(10,comb(7,0)); P(11,f(5)); P(12,perm(12,2)); P(13,comb(12,2)); P(14,comb(8,5)); P(15,arr('BANANA'))
# added examples
A4(1,'=%d'%(4*5*3)); A4(2,'=%d'%comb(9,0),'=%d'%comb(9,9)); A4(3,'=%d'%comb(5,2)); A4(4,'=%d'%arr('SUCCESS'))
done()
