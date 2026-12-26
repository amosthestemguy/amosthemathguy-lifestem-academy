from sympy import *
x,y=symbols('x y'); r=Rational
inv=lambda f,g:simplify(f.subs(x,g)-x)==0 and simplify(g.subs(x,f)-x)==0
assert all(inv(*p) for p in [(3*x-7,(x+7)/3),(x+6,x-6),(4*x,x/4),(x/2+5,2*x-10),(2/(x-3),2/x+3),((2*x+1)/(x-3),(3*x+1)/(x-2)),(2*x+1,(x-1)/2)])
X=symbols('X',positive=True) # odd cube roots checked on t=cube root
t=symbols('t',real=True)
assert expand((t**3+2)-2)==t**3  # x^3+2 -> subtract 2 -> cube root gives t
assert not inv(3*x+6,x/3-6) and expand((3*x+6).subs(x,x/3-6))==x-12
assert (2*0-2,2*2-2)==(-2,2) and (r(-2,2)+1,r(2,2)+1)==(0,2) and inv(2*x-2,x/2+1) and sqrt(X**2)==X
# practice
assert all(inv(*p) for p in [(x-9,x+9),(-5*x,-x/5),(2*x+1,(x-1)/2),(8-4*x,(8-x)/4),(r(2,3)*x-4,r(3,2)*x+6),(4/(x+1),4/x-1),((x+3)/(x-2),(2*x+3)/(x-1)),(x-8,x+8),(5*x-10,x/5+2)])
assert expand((t**3-5)+5)==t**3 and expand((2*x+6).subs(x,x/2-6))==x-6 and sqrt((X**2+1)-1)==X
# by hand: Examples 1, 2, 16 and practice 1, 2, 8, 15 (swapping pairs, one-to-one)
# added examples: 11, 12, 18, 19
assert all(inv(*p) for p in [(10-3*x,(10-x)/3),(x+5,x-5)]) and not inv(x+5,1/(x+5)) and expand((X-0)**2-4+4)==X**2 and sqrt((X**2-4)+4)==X and abs(1.5874**3-4)<.001
