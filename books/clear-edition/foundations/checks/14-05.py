from kit_14 import *
t = T('topics/14-05.tex'); E, P = t.E, t.P
fac = lambda n: {d for d in range(1, n+1) if n % d == 0}; pr = lambda n: fac(n) == {1, n} and n > 1; S = lambda s: '\\{' + ','.join(map(str, sorted(s))) + '\\}'
U = set(range(1, 13)); A = fac(12); B2 = {x for x in U if x % 2 == 0}
E(1, S(A), len(A)); assert 4 in A and 5 not in A; E(2, '4\\inA', '5\\notinA'); E(3, S(range(1, 10, 2))); t.ex[3] = t.ex[3].replace('& In either circle.\\\\\n\\qquad ', ''); E(4, S(A & B2), S(A | B2), S(U-A))
assert not {2,3,4} & {9,10,11}; E(5, '\\varnothing'); E(6, 2**2); E(7, 2**4); p = set(filter(pr, range(20))); q = set(range(1, 20, 2)); E(8, len(p), len(q), len(p & q), len(p | q))
E(9, 45-(27+22-9)); E(10, 32+26-(50-4)); E(11, 8+5+3+6, 40-(8+5+7+6+3+4+5)); t.W(24+19-(40-8))
v, w = set('aeiou'), set('abcde'); P(1, S(fac(10))); P(2, S(v & w)); P(3, S(v | w)); P(4, S(set(range(1, 11))-{3,6,9})); assert not {1,3,5} & {2,4,6}; P(5, '\\varnothing'); P(6, 2**3); P(7, S(filter(pr, fac(18)))); P(8, 15+12-5); P(9, 30-(18+12-5), 18-5)
P(10, 35+30-60); a = set(range(3, 16, 3)); b = set(range(5, 16, 5)); P(11, S(a & b), len(a | b)); P(12, 7+5+3+4, 5+6+4); x = 50+38-(80-12); P(13, x, 50-x); P(14, 9/(1-F(3,5)-F(1,2)+F(1,5))); t.done()   # Venn pictures checked by eye
