from _c567 import *
from math import comb,perm,factorial as fa
from itertools import permutations
def rec(u,g,m):
    o=[]
    for _ in range(m): u=g(u);o.append(u)
    return o
E(1,*rec(3,lambda u:2*u-1,3));E(2,Rational(8)/(1-Rational(6,10)));E(3,sum(3*i*i+2*i for i in range(1,11)));E(4,perm(8,3));E(5,comb(8,3));E(6,len(set(permutations('BANANA'))));E(7,comb(6,3)*comb(5,2));e=Poly((x+2)**4,x).all_coeffs();assert e==[1,8,24,32,16];E(8,'x^4+8x^3+24x^2','32x+16');E(9,Poly((2+3*x)**5,x).coeff_monomial(x**3));E(10,'%.4f'%1.01**4)
P(1,*rec(2,lambda u:3*u+1,3));P(2,Rational(5)/(Rational(1,4)));P(3,sum(i*i for i in range(1,13)));P(4,sum(4*i-1 for i in range(1,9)));P(5,perm(7,3),comb(7,3));P(6,len(set(permutations('LAGOS'))));P(7,len(set(permutations('ABUJA'))));P(8,fa(5));P(9,comb(5,2)*comb(7,4))
assert expand((1+x)**5)==1+5*x+10*x**2+10*x**3+5*x**4+x**5;P(10,'1+5x+10x^2+10x^3+5x^4+x^5');assert expand((x-3)**3)==x**3-9*x**2+27*x-27;P(11,'x^3-9x^2+27x-27');P(12,Poly((3+2*x)**4,x).coeff_monomial(x**2));P(13,'%.3f'%1.02**5)
done()
