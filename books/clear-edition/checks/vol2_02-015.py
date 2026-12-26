from sympy import *
x,a,n=symbols('x a n')
F=lambda S:len({p[0] for p in S})==len(set(S))
assert [F(s) for s in ([(1,4),(2,-3),(1,6),(5,0)],[(1,2),(2,4),(3,6)],[(1,2),(3,2),(5,2)],[(1,2),(1,3)],[(0,5),(2,5),(4,7)],[(-1,3),(2,0),(-1,-3)])]==[0,1,1,0,1,0]
v=lambda e,k:expand(e.subs(x,k)); s=lambda e,k:sorted(solve(e-k,x))
assert [v(3*x-2,4),v(x**2+1,-3),v(2*x**2-3*x+1,-2),v(x**2-2*x,a+1),v(2*x**2-3*x+1,a+1)]==[10,10,15,a**2-1,2*a**2+a]
assert [s(2*x,14),s(5-4*x,-11),s(x**2-5,11)]==[[7],[4],[-4,4]] and 3**2+4**2==25
assert [v(5*x-7,3),v(5*x-7,-2),v(x**2-2*x,-3),v(-x**2+4,-1),v(4*x+3,a+2),v(x**2+x,a-1)]==[8,-17,15,3,4*a+11,a**2-a]
assert [s(3*x-5,16),s(8-3*x,20),s(x**2+2,27),s(12*x+5,89),v(12*x+5,6),(v(3*x+1,5)-v(3*x+1,2))/3]==[[7],[-4],[-5,5],[7],77,3]
# by hand: vertical line tests (Examples 4, 5; practice 4), constant functions g=5, p=-8
# added examples: 6, 13, 14, 18
assert v(x**2,x+3)==x**2+6*x+9 and (v(2*x+5,6)-v(2*x+5,1))/5==2 and v(15*x+20,3)==65 and s(15*x+20,95)==[5]
