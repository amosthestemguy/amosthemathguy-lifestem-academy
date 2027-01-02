from decimal import Decimal as D; from math import sqrt,isqrt; from readpr import check
t={1:'13.4',2:'13.09',3:'13.45',4:'13.1'}; o=sorted(t,key=lambda k:D(t[k])); assert o[0]==2
good=[x for x in('12.46','12.56','12.4','12.53') if abs(D(x)-D('12.5'))<=D('.05')]
assert D('3.844')*10**5==384400 and isqrt(30)==5 and isqrt(30)**2!=30
check('missions/05',[[*(t[k] for k in o),o[0]],D('12.12')-D('9.58'),sum(map(D,('12.8','13.05','12.67','13.2'))),'%.1f m/s'%(100/9.58),(D('1.106'),'1.1'),good,D('4.2')/D('.35'),r'$3.844\times 10^5$ km; 380,000',(5,6,round(sqrt(30),1))])
