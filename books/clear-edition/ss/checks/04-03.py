from _c0104 import *
t=T('04-03'); P,E=t.P,t.E; x,k=symbols('x k'); f=symbols('t')
for n,q in((1,x**2+7*x+12),(2,x**2-2*x-3),(3,x**2-9*x+20),(4,x**2-10*x+25),(5,x**2-6*x),(6,4*x**2-25),(7,2*x**2+9*x+4),(8,3*x**2-5*x-2),(9,x*(x-3)-28)): E(n,*solve(q))
E(10,(x-3)*(x+5));assert set(solve(x**2+2*x-15))=={3,-5} and r'x^2+2x-15=0' in t.ex[9][1];assert set(solve(2*x**2+5*x-3))=={Rational(1,2),-3};E(11,2*x**2+5*x-3)
pos=lambda q:[v for v in solve(q) if v>0][0]
v=pos(x*(x+5)-84);E(12,v);assert (v,v+5)==(7,12) and '7 cm and 12 cm' in t.ex[11][1];v=pos(x*(x+2)-168);E(13,v);assert v+2==14 and '12 and 14' in t.ex[12][1]
t.W(*solve(20*f-5*f**2-15),*[z for z in solve(20*f-5*f**2) if z])
for n,q in((1,x**2+8*x+15),(2,x**2-11*x+24),(3,x**2+x-20),(4,x**2-4*x-21),(5,x**2+12*x+36),(6,x**2+9*x),(7,3*x**2-12*x),(8,9*x**2-16),(9,2*x**2+11*x+5),(10,5*x**2-13*x-6),(11,6*x**2-7*x+2),(12,(x+1)*(x-2)-10),(17,x+x**2-56)): P(n,*solve(q))
assert set(solve(x**2-5*x-14))=={-2,7};P(13,x**2-5*x-14);assert set(solve(3*x**2-5*x+2))=={Rational(2,3),1};P(14,3*x**2-5*x+2);v=pos(x*(x+3)-70);P(15,v,v+3);v=pos(x*(x+2)-143);P(16,v,v+2);P(18,solve(9-3*k+18)[0],6);t.done()
