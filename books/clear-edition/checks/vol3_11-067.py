from math import isqrt,cos,sin,radians,sqrt
from sympy import symbols,solve
x=symbols('x'); leg=lambda h,a:isqrt(h*h-a*a)
assert [leg(13,5),leg(17,8),leg(10,6),leg(25,7)]==[12,15,8,24] and all(leg(h,a)**2+a*a==h*h for h,a in((13,5),(17,8),(10,6),(25,7)))
assert solve(3*x+1-5*x+15,x)==[8] and 3*8+1==25 and solve(4*x-1-2*x-7,x)==[4] and solve(5*x-3*x-24,x)==[12]
b=(3*cos(radians(35)),3*sin(radians(35)))      # SSA picture: BC1 = BC2 = 2
assert all(abs(sqrt((b[0]-c)**2+b[1]**2)-2)<.002 for c in(1.437,3.478))
# By hand: tests Ex 1-4, Pr 1-5; proofs Ex 8-10, Pr 10-12.
# Added examples (numbers above are from before they were added):
assert solve(4*x+5-2*x-35,x)==[15] and 4*15+5==65 and leg(15,12)==9 and 81+144==225
