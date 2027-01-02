from sympy import *
x=symbols('x',real=True); C=lambda f,g:expand(f.subs(x,g)); N=lambda f,g,a:f.subs(x,g.subs(x,a))
assert [N(x+3,2*x,1),N(2*x,x+3,1),N(x**2,x-1,3),N(x-1,x**2,3),N(x+5,x+5,0)]==[5,8,4,8,10]
F=dict(zip(range(1,5),[6,0,-5,9]));G=dict(zip(range(1,5),[2,4,1,3])); assert F[G[2]]==9
assert [C(2*x-3,x**2+1),C(x**2+1,2*x-3),C(5*x+2,x-4),C(2*x-1,(x+1)/2)]==[2*x**2-1,4*x**2-12*x+10,5*x-18,x]
assert C(sqrt(x),x+7)==sqrt(x+7) and C(x+7,sqrt(x))==sqrt(x)+7
assert C(sqrt(x),3*x+4)==sqrt(3*x+4) and expand((x**4).subs(x,3*x-5)-(3*x-5)**4)==0 and (1/x).subs(x,x**2+1)==1/(x**2+1)
assert [N(x+4,3*x,2),N(3*x,x+4,2),N(2*x+1,x**2-3,2),N(x**2-3,2*x+1,2),N(2*x-3,x**2+1,-2),N(x**2+1,2*x-3,3),N(3*x-2,3*x-2,1),G[G[1]],F[G[3]]]==[10,18,3,22,7,10,1,4,6]
assert [C(3*x,x+4),C(3*x,x/3),C(4*x-1,2*x+5),C(x**2,x-6),C(x**2+2*x,x+1)]==[3*x+12,x,8*x+19,x**2-12*x+36,x**2+4*x+3]
assert expand((x**3).subs(x,2*x-9)-(2*x-9)**3)==0 and Abs(x).subs(x,5*x+2)==Abs(5*x+2)
# added examples: 7, 13, 17, 18
assert N(4*x,x+2,3)==20 and C(x**2-3*x,x+2)==x**2+x-2 and (5/x).subs(x,x-6)==5/(x-6) and C(x+9,sqrt(x))==sqrt(x)+9
