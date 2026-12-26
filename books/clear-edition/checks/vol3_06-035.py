from sympy import *
d=pi/180;s2,s3=sqrt(2),sqrt(3)
cis=lambda r,a:r*(cos(a*d)+I*sin(a*d))
eq=lambda x,y:simplify(expand(expand_trig(x)-y))==0 or abs(N(x-y,30))<1e-25
def polar(z,r,a): assert simplify(Abs(z))==r and simplify((arg(z)/d)%360-a)==0 and eq(cis(r,a),z),z
for q in((1+I*s3,2,60),(-3+3*I,3*s2,135),(-1+I*s3,2,120),(2*I,2,90),(1+I,s2,45),(s3+I,2,30),(-2+2*I,2*s2,135),(Integer(-5),5,180),(1-I*s3,2,300),(Integer(-8),8,180)):polar(*q)
assert Abs(3+4*I)==5
for r,a,z in((4,210,-2*s3-2*I),(6,135,-3*s2+3*s2*I),(2,0,2),(6,60,3+3*s3*I),(4,270,-4*I)):assert eq(cis(r,a),z)
assert eq(cis(4,50)*cis(2,20),cis(8,70)) and eq(cis(4,50)/cis(2,20),cis(2,30)) and eq(cis(2,30)*cis(5,45),cis(10,75)) and eq(cis(2,30)/cis(5,45),cis(Rational(2,5),345)) and eq(cis(3,100)*cis(2,80),-6)
assert eq(cis(3,40)*cis(5,25),cis(15,65)) and eq(cis(12,110)/cis(4,50),Rational(3,2)+3*s3/2*I)
assert expand((1+I)**8)==16 and expand((s3+I)**6)==-64 and expand((-3+3*I)**2)==-18*I and eq(cis(2,40)**3,-4+4*s3*I)
assert expand((1+I)**4)==-4 and expand((1+I*s3)**3)==-8 and eq(cis(2,15)**4,8+8*s3*I)
def roots_(z,n,R): assert len(set(R))==n and all(expand(w**n)==z for w in R)
roots_(8,3,[2,-1+I*s3,-1-I*s3]);roots_(-8,3,[1+I*s3,-2,1-I*s3]);roots_(2*I,2,[1+I,-1-I]);roots_(27,3,[3,-Rational(3,2)+3*s3/2*I,-Rational(3,2)-3*s3/2*I]);roots_(16,4,[2,2*I,-2,-2*I]);roots_(-9,2,[3*I,-3*I])
# added examples
import cmath as _c, math as _m
_p=lambda r,d:_c.rect(r,_m.radians(d))
assert abs(_p(2**.5,225)-(-1-1j))<1e-9 and abs(_p(2,300)-(1-3**.5*1j))<1e-9 and abs(_p(8,170)/_p(2,50)-(-2+2*3**.5*1j))<1e-9
