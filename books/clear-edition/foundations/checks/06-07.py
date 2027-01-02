from fractions import Fraction as F; from readpr import check
d=lambda a,b,c:F(b)/F(a)*F(c)   # direct: a->b, so c->?
v=lambda a,b,c:F(a)*F(b)/F(c)   # inverse
assert d(5,3500,8)==5600 and d(6,90,10)==150 and d('4.20',3,7)==5 and divmod(5000,2450//7)==(14,100)
assert v(6,10,4)==15 and v(30,12,40)==9 and v(60,4,80)==3 and F(6*12-6*4,4)==12 and 4*F('0.80')>3 and F('2.40')/3>F(6,8) and v(3,40,5)==24
assert F(3,400)>F('4.20')/600 and F('4.50')/6<F(8,10)
check('topics/06-07',[d(4,2,7),d(12,2400,5),d(3,45,8),d(6,30,10),d(63,9,91),v(8,6,12),v(5,24,8),v(20,18,15),v(72,5,90),F(10*9-10*3,6),'direct','inverse',(600,F('4.20')),(6,F('4.50')),d(4,300,10),v(24,5,30)])
