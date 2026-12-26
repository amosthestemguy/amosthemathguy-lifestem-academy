from sympy import *
x=symbols('x'); i=I; E=lambda e:expand(e); S=lambda p:set(solve(p,x)); D=lambda a,b:expand(radsimp(simplify(a/b)))
# examples
assert sqrt(-25)==5*i and sqrt(-48)==4*i*sqrt(3) and sqrt(-4)*sqrt(-9)==-6
assert i**27==-i and i**102==-1 and i**40==1 and (27%4,102%4,40%4)==(3,2,0)
assert E((2+i)+(3-4*i))==5-3*i and E((6-2*i)-(1-5*i))==5+3*i and E((2+5*i)*(3-i))==11+13*i and E((4-3*i)**2)==7-24*i and E((3+2*i)*(3-2*i))==13
assert D(3+2*i,1-i)==Rational(1,2)+5*i/2 and D(4,2-i)==Rational(8,5)+4*i/5 and D(6-i,3*i)==-Rational(1,3)-2*i
assert S(x**2+16)=={4*i,-4*i} and S(x**2-2*x+5)=={1+2*i,1-2*i} and S(x**2+6*x+13)=={-3+2*i,-3-2*i}
# practice
assert sqrt(-81)==9*i and sqrt(-12)==2*i*sqrt(3) and simplify(sqrt(-2)*sqrt(-8))==-4 and i**6==-1 and i**53==i and conjugate(3-5*i)==3+5*i
assert E((7-2*i)+(-3+6*i))==4+4*i and E((1+4*i)-(5-3*i))==-4+7*i and E((1+i)*(1-i))==2 and E((3-2*i)*(4+i))==14-5*i and E((2+3*i)**2)==-5+12*i
assert D(1,3+i)==Rational(3,10)-i/10 and D(5+i,2-3*i)==Rational(7,13)+17*i/13
assert S(x**2+49)=={7*i,-7*i} and S(x**2-4*x+13)=={2+3*i,2-3*i} and E((1+i)**6)==-8*i
# added examples
assert E(3*i*4*i)==-12 and E((1+i)**2)==2*i and E((1+i)**4)==-4 and S(2*x**2+36)=={3*i*sqrt(2),-3*i*sqrt(2)}
