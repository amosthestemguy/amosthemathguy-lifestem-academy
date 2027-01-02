from kit_789 import *
T = Topic('09-04'); E, P, W = T.E, T.P, T.W
B = lambda n: inbase(n, 2)+r'\inb'
E(1, int('1101', 2)); E(2, int('101110', 2)); E(3, int('10011', 2)); E(4, B(5)); E(5, B(20)); E(6, B(13)); E(7, B(26)); E(8, B(40)); E(9, int('11011', 2), 27-26); W(int('10110', 2), 2**5-1)
import re, os
t = open(os.path.dirname(os.path.abspath(__file__))+'/../topics/09-04.tex').read()
for b, n, s in re.findall(r'\\ladder\{(\d+)\}\{(\d+)\}\{([^}]*)\}', t):    # the division ladders
    n = int(n)
    for q in s.split(','): assert [int(z) for z in q.split('/')] == list(divmod(n, int(b))); n //= int(b)
    assert n == 0
for k, s in enumerate(['11', '101', '1110', '111111', '110110'], 1): P(k, int(s, 2))
for k, n in enumerate([6, 9, 15, 31, 45, 64, 100], 6): P(k, B(n))
P(12, len(inbase(100, 2))); P(13, 11, 11-int('1010', 2)); P(14, int('100101', 2)); T.done()
