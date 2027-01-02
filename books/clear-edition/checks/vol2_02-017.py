from sympy import *
x,h=symbols('x h')
A=lambda f,a,b:simplify((f.subs(x,b)-f.subs(x,a))/(b-a))
assert [A(x**2+1,1,4),A(4*x,1,3),A(x**2,2,4),A(x**2,-3,1),A(3*x**2+2*x,2,5),A(x**2-4*x,1,1+h)]==[5,4,6,-2,23,h-2] and Rational(-2-10,6)==-2
c=lambda f:[(p,f.subs(x,p),sign(diff(f,x,2).subs(x,p))) for p in sorted(solve(diff(f,x),x))]
assert [c(x**2-4),c(5-(x-2)**2),c(x**3-3*x)]==[[(0,-4,1)],[(2,5,-1)],[(-1,2,-1),(1,-2,1)]] and diff(-2*x+7,x)<0
assert [A(5*x-2,1,4),A(x**2,0,2),A(x**2,1,4),A(x**2-3*x,-1,2),A(sqrt(x),4,9),A(5*x**2,1,4),A(200*Rational(11,10)**x,0,2),A(x**2+2*x,1,1+h)]==[5,2,5,-2,Rational(1,5),25,21,h+4]
assert diff(4*x-9,x)>0 and [c(x**2),c(6-(x-1)**2),c((x+3)**2-8),c((x-4)**2+1),c((x+3)**2*x+1)]==[[(0,0,1)],[(1,6,-1)],[(-3,-8,1)],[(4,1,1)],[(-3,1,-1),(-1,-3,1)]]
# added examples: 8, 9, 14, 15
assert A(x**2+2*x,1,3)==6 and A(60*2**x,0,3)==140 and c((x-5)**2+2)==[(5,2,1)]
q=lambda t:abs(t+2)-3; assert min((q(Rational(i,4)),Rational(i,4)) for i in range(-40,41))==(-3,-2) and q(-3)>q(-2)<q(-1)
