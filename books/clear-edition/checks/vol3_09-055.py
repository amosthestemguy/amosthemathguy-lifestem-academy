# Name-the-property items checked by hand: Ex 1-6, Pr 1-7. Every solution line is checked to be an equivalent equation.
from sympy import *
x,P,l,w,A,b,h,C,r=symbols('x P l w A b h C r',positive=True); x=symbols('x')
def chain(v,*eqs):
    for L,R in eqs: assert solve(L-R,x)==[v]
chain(6,(3*(2*x-5),21),(6*x-15,21),(6*x,36)); chain(9,(4*(x-3),2*x+6),(4*x-12,2*x+6),(2*x-12,6),(2*x,18))
chain(7,((2*x+1)/3,5),(2*x+1,15),(2*x,14)); chain(7,(4*x+9,7*x-12),(9,3*x-12),(21,3*x))
assert simplify(solve(2*l+2*w-P,l)[0]-(P-2*w)/2)==0 and simplify(solve(b*h/2-A,b)[0]-2*A/h)==0 and solve(2*pi*r-C,r)==[C/(2*pi)]
chain(7,(2*x+x+4,25),(3*x+4,25),(3*x,21)); assert 2*7+7+4==25
chain(8,(x-6,2)); chain(12,(x/4,3)); assert expand(5*(x-2))==5*x-10 and expand(2*(x+1))==2*x+2
chain(9,(3*x-7,20),(3*x,27)); chain(-4,(2*x+11,3),(2*x,-8)); chain(9,(5*(x-2),35),(5*x-10,35),(5*x,45))
chain(6,(6*x-5,2*x+19),(4*x-5,19),(4*x,24)); chain(7,((3*x-1)/4,5),(3*x-1,20),(3*x,21)); chain(7,(3*x+x+5,33),(4*x+5,33),(4*x,28))
# added examples
assert 5*(7-3)==20 and all(((50*h+40)-40)/50==h for h in range(9))
