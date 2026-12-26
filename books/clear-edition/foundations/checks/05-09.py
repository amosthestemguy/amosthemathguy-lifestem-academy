from decimal import Decimal as D,ROUND_HALF_UP; from readpr import check,prs
dp=lambda x,n:D(x).quantize(D(1).scaleb(-n),ROUND_HALF_UP)
sf=lambda x,n:D(x).quantize(D(1).scaleb(D(x).adjusted()-n+1),ROUND_HALF_UP)
def f(x): return format(x,'f')
assert [f(dp('36.4849',2)),f(dp('4.276',1)),f(dp('5.0496',3))]==['36.48','4.3','5.050']
cnt=lambda s:len(s.replace(',','').replace('.','').lstrip('0'))
assert cnt('0.0705')==3 and cnt('2,050.7')==5 and cnt('0.0408')==3
assert [int(sf('586431',2)),int(sf('7481',1)),f(sf('0.004072',2)),f(sf('36.4849',3)),f(sf('29.97',3))]==[590000,7000,'0.0041','36.5','30.0']
o=lambda x:sf(x,1); assert o('48.7')*o('6.12')/o('0.52')==600 and D('8.4')-D('.05')==D('8.35') and o('384400')/o('5120')==80
w=[f(dp('5.0981',2)),f(dp('0.6547',1)),f(dp('12.3456',3)),str(cnt('0.00306')),sf('4362',1),sf('27548',3),f(sf('0.0683',1)),f(sf('0.03852',2)),sf('3998',2),f(sf('0.9962',2))[:3],f(sf('2.0349',3)),o('39.2')*o('21.4'),o('612')*o('0.48')/o('29.3'),(sf('59872',1),sf('59872',2)),(D('23.5'),D('24.5')),(sf('923768',3),sf('923768',1))]
from fractions import Fraction
w=[x if isinstance(x,str) else tuple(Fraction(y) for y in (x if isinstance(x,tuple) else (x,))) for x in w]
check('topics/05-09',w)
