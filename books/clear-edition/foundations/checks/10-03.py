from _c10 import *
ex,pr=load('10-03'); assert (len(ex),len(pr))==(14,16)
for n,(q,b) in enumerate(ex,1):
    if n!=6: chain(q,b)
x=Symbol('x'); assert expand(5*(x+3))==5*x+15 and expand(x*(x+3))==x**2+3*x and expand((x+3)*(x+5))==x**2+8*x+15 # example 6
A=expand((50+2*x)*(25+2*x)); assert A==4*x**2+150*x+1250 and A.subs(x,3)==36+450+1250==1736
for q,a in pr[:15]: exact(q,a)
assert expand((10+2*x)*(8+2*x))==4*x**2+36*x+80; print('ok')
