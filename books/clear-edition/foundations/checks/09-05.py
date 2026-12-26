from kit_789 import *
import re, os
T = Topic('09-05'); E, P, W = T.E, T.P, T.W
E(1, int('234', 5)); E(2, int('2103', 4)); E(3, int('157', 8)); E(4, inbase(47, 5)); E(5, inbase(100, 8)); E(6, int('212', 3), inbase(23, 5)); E(7, int('110111', 2), inbase(55, 8))
assert inbase(47, 16) == '2F'; E(8, r'2{F}'); E(9, int('A3', 16)); E(10, 'not allowed'); E(11, (17-5)/2); W(int('FF', 16), int('80', 16), 0)
t = open(os.path.dirname(os.path.abspath(__file__))+'/../topics/09-05.tex').read()
for b, n, s in re.findall(r'\\ladder\{(\d+)\}\{(\d+)\}\{([^}]*)\}', t):
    n = int(n)
    for q in s.split(','): assert [int(z) for z in q.split('/')] == list(divmod(n, int(b))); n //= int(b)
    assert n == 0
assert inbase(19, 2) == '10011'
B = lambda n, b: inbase(n, b)+r'\inb'
P(1, int('43', 5)); P(2, int('1202', 3)); P(3, int('265', 7)); P(4, int('72', 8)); P(5, B(19, 3)); P(6, B(38, 5)); P(7, B(75, 8)); P(8, B(94, 6)); P(9, B(11, 4)); P(10, B(124, 7))
assert inbase(60, 16) == '3C'; P(11, '3{C}'); P(12, int('1B', 16)); P(13, r'123\inb{three}', r'708\inb{eight}'); P(14, (22-4)/3); P(15, int('231', 6), r'231\inb'); T.done()
