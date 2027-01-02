from kit_789 import *
from decimal import Decimal as D
T = Topic('09-03'); E, P, W = T.E, T.P, T.W
def sf(x):
    x = D(str(x)).normalize(); n = x.adjusted(); a = (x.scaleb(-n)).normalize(); return r'%s\times10^{%d}' % (a, n)
def alt(x): return sf(x).replace('{', '').replace('}', '') if D(str(x)).adjusted() in range(0, 10) else sf(x)
E(1, alt(45000000)); E(2, alt(7300)); E(3, alt(150000000)); E(4, sf('0.00062')); E(5, sf('0.0045')); E(6, 3.2e5); E(7, 6.1e-3); assert 2e5 > 9e4; E(8, 200000)
E(9, alt(D(30000)*2500)); E(10, alt(D(600000)*4000)); E(11, alt(D(9*10**7)/30000)); E(12, alt(D(1200)/D('0.04'))); W(1.5e8/3e5, 8, 20); assert 8*60+20 == 500
P(1, sf(885)); P(2, sf(60000)); P(3, sf(920000)); assert round(923768, -4) == 920000; P(4, sf('0.000744')); P(5, sf('0.02')); P(6, 8.7e5); P(7, 9e-4); assert 2e-2 > 8e-3; P(8, sf('0.02'))
P(9, sf(2000*400000)); P(10, sf(50000*600000)); P(11, sf(D('0.7')*D('0.002'))); P(12, sf(D(840000)/D('0.07'))); P(13, sf(D(240000)*D('0.05'))); P(14, sf(28000*5)); T.done()
