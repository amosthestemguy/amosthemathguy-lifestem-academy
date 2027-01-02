from sympy import *
x,t,p,V=symbols('x t p V',positive=True); v=lambda f,s:(solve(diff(f,s),s)[0],f.subs(s,solve(diff(f,s),s)[0]))
z=symbols('z',real=True); i=I
assert v(-16*t**2+64*t+5,t)==(2,69) and solve(x*(x+2)*(x+3)-90,x)==[3] and expand((z-3)*(z**2+8*z+30))==z**3+5*z**2+6*z-90
sol=lambda e:solveset(e,z,S.Reals)&Interval.open(0,oo)
assert sol((2400+5*z)/z<=9)==Interval(600,oo) and [(2400-4*c)/c for c in(100,1000)]==[20,-1.6]
# practice
w,A=v(x*(200-2*x),x); assert (w,200-2*w,A)==(50,100,5000)
assert sol(-16*z**2+48*z>32)==Interval.open(1,2) and v(-20*p**2+600*p,p)==(15,4500)
assert 2*(10-4)*(16-4)==144 and factor(z**3+6*z**2+11*z+6)==(z+1)*(z+2)*(z+3) and solve(x*(x+1)*(x+4)-36,x)==[2]
assert limit((1200+4*x)/x,x,oo)==4 and sol(20*z/(z**2+4)>=4)==Interval(1,4)
r=cbrt(3*V/(4*pi)); assert simplify(Rational(4,3)*pi*r**3-V)==0 and simplify(r.subs(V,36*pi))==3 and expand((2+3*i)*(4-i))==11+10*i
