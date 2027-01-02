from _c0104 import *
t=T('01-99'); P,M=t.P,t.M
V=lambda d,b:sum(int(c)*b**i for i,c in enumerate(reversed(d)))
def D(n,b):
    s=''
    while n: s=str(n%b)+s;n//=b
    return s
one=lambda f,lo=2,hi=300:(lambda r:r[0] if len(r)==1 else r)([b for b in range(lo,hi) if f(b)])
M(1,one(lambda b:V('45',b)==37,6));M(2,D(V('324',5),8)+'_{');M(3,one(lambda y:V(f'1{y}2',4)==26,0,4));M(4,D(V('10011',2),4)+'_{');M(5,-11%4);M(6,63%11)
M(7,'Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split()[80%7]);M(8,one(lambda x:(4*x-3)%5==0,0,5));M(9,'0.0070');M(10,Rational(1515,100));M(11,Rational(300,48));M(12,Rational(13,2)**2)
b=one(lambda b:V('52',b)+V('34',b)==V('106',b),7);P(13,b,V('106',b),D(V('106',b),6)+'_{')
P(14,*[' '.join(str(r*c%6) for c in range(1,6)) for r in range(1,6)],one(lambda x:(5*x-2)%6==0,0,6));assert {2*x%6 for x in range(6)}=={0,2,4}
R=lambda s:Rational(s);P(15,*map(R,('39.5','40.5','24.5','25.5')),R('40.5')*R('25.5'),2*(R('40.5')+R('25.5')),Rational(str(round(200/132,2))))
P(16,f'{(8+63-1)%12+1} o',2**30%10,38/R('0.95')); t.done()
