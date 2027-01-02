from sympy import *
x,k=symbols('x k');R=Rational;I=lambda f,a,b:integrate(f,(x,a,b))
assert I(2*x,1,3)==8 and I(3*x**2+4*x,0,2)==16 and I(x**2-2*x+5,-1,2)==15 and R(8,3)-4+10==R(26,3)
def rs(n,b=2):w=R(b,n);return sum(w*(w*i)**2 for i in range(1,n+1))
assert rs(4)==R('3.75') and rs(20)==R('2.87') and I(x**2,0,2)==R(8,3) and I(x**2+1,1,3)==R(32,3)
def enc(f):a,b=sorted(solve(f,x));return abs(I(f,a,b))
assert enc(6*x-x**2)==36 and enc(x**2-4*x)==R(32,3) and I(x-2,0,2)==-2 and I(x-2,2,5)==R(9,2) and I(x-2,0,5)==R(5,2) and solve(x**2-2*x)==[0,2] and I(2*x-x**2,0,2)==R(4,3)
assert 3 in solve(k*k+k-12) and I(2*x+1,0,3)==12 and I(12*x-x**2,0,6)==144 and expand((x-1)*(5-x))==-x**2+6*x-5 and enc((x-1)*(5-x))==R(32,3) and enc(4-x**2)==R(32,3)
assert [I(*a) for a in((2*x,0,3),(6*x**2,1,2),(4,2,5),(x**3+1,0,2),(3*x**2-2*x,-1,1),(6/x**2,1,3),(3*x**2,0,2),(2*x+5,1,4),(4*x**3-2*x,0,1),(3*x**2+2,1,3),(6*x,0,4),(4*x-x**2,1,2))]==[9,14,12,6,2,4,8,30,0,30,48,R(11,3)]
assert [enc(f) for f in(3*x-x**2,9-x**2,x**2-2*x,x**2-5*x+4)]==[R(9,2),36,R(4,3),R(9,2)] and -I(x-1,0,1)+I(x-1,1,3)==R(5,2) and rs(3,3)==14 and I(x**2,0,3)==9 and solve(x**2-5*x+4)==[1,4]
print('ok')
