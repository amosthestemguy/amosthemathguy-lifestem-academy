from kit_789 import *
from math import log10
T = Topic('09', 'missions'); E, P = T.E, T.P
E(1, 10**(-4+10)); E(2, inbase(19, 2)+r'\inb'); P(1, 8.8e3, 1e-4); P(2, 1.6e-2/8e-6); P(3, round(1.4e9/1.3e7, -1)); P(4, 3.84/3); P(5, 7+4); P(6, int('101101', 2))
a, b = int('10110', 2), int('1101', 2); P(7, inbase(a+b, 2)+r'\inb', a, b, a+b); P(8, 2**32//2**20); assert round(3/log10(2)) == 10; P(9, round(3/.3010)); T.done()
for x, y in [(8e-6, -5.097), (8.8e3, 3.944), (1.3e7, 7.114), (1.4e9, 9.146)]: assert round(log10(x), 3) == y   # places on the picture
