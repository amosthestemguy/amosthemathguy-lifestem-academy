from _c14 import *
from itertools import permutations
t=T('01-02');E,P=t.E,t.P;oe=lambda n:'odd' if n%2 else 'even'
# pictures drawn by code from the number: pairs of 6, 9, 11, 5 and 3, 10, 13; 2 groups of 4; grid 1-40 with even numbers colored
E(1,6//2,oe(6));E(2,9//2,9%2,oe(9));E(3,8//2,oe(8));E(4,11//2,11%2,oe(11));E(5,'0,\\ 2,\\ 4,\\ 6,\\ 8');E(6,'14 is '+oe(14));E(7,'87 is '+oe(87));E(8,'350 is '+oe(350))
E(9,*range(31,40,2));E(10,5+3,'8 is '+oe(8));E(11,14+7,'21 is '+oe(21));S=[n for n in range(16,20) if n%2==0 and n>17];assert S==[18];E(12,18)
t.W(*[n for n in(23,38,41,56,70) if n%2==0])
P(1,oe(10));P(2,13,oe(13))
for i,n in enumerate((5,27,36,50,481),3):P(i,oe(n))
P(8,', '.join(str(n) for n in range(22,31) if n%2==0));P(9,50);P(10,59);P(11,'Yes',15%2);P(12,'odd: 9, 17, 31','even: 4, 12, 20');P(13,oe(16),9+7)
S=[n for n in range(31,40) if n%2 and n//10+n%10==10];assert len(S)==1;P(14,S[0])
P(15,max(100*a+10*b+c for a,b,c in permutations((3,6,8)) if c%2));t.done()
