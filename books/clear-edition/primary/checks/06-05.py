from decimal import Decimal as D,ROUND_HALF_UP as U
dp=lambda x,n:str(D(x).quantize(D(1).scaleb(-n),U))
def sf(x,n):
    x=D(x);return x.quantize(D(1).scaleb(x.adjusted()-n+1),U)
ns=lambda s:len(s.replace('.','').lstrip('0'))
# pictures: pencil 6.7; dots 2.08/5.2=.4 of 2.3..2.4, 4.16/5.2=.8, 1.934/5.2=.372; rectangle 48x21 v 50x20; practice dot 3.5/5=.7 -> 7.17
assert abs(1.934/5.2-.372)<.001 and dp('6.7',0)=='7'
assert dp('2.34',1)==dp('2.346',1)=='2.3' and dp('14.678',2)=='14.68' and dp('12.96',1)=='13.0' and 48*21==1008 and 19*395==7505 and 600//30==20
assert sf('48372',2)==48000 and sf('63850',2)==64000 and ns('0.0408')==3 and str(sf('0.007265',2))=='0.0073' and str(sf('5.0496',3))=='5.05' and dp('5.0496',3)=='5.050'
assert sf('59872',1)==60000==sf('59872',2)
assert dp('7.17',1)=='7.2' and dp('3.72',1)=='3.7' and dp('5.68',1)=='5.7' and dp('0.458',2)=='0.46' and dp('7.0349',2)=='7.03' and ns('0.0705')==3
assert sf(39,1)*sf(52,1)==2000 and sf(498,1)+sf(307,1)+sf(196,1)==1000 and sf(7481,1)==7000 and sf(3762,2)==3800 and sf(85049,3)==85000 and str(sf('0.0596',2))=='0.060' and dp('9.996',2)=='10.00' and sf(31,1)*sf(4850,1)==150000 and 31*29==899
