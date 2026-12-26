from sympy import *
x,a,p,q,b,y=symbols('x a p q b y');R=Rational
D=lambda e,v:diff(e,x).subs(x,v)
tan=lambda e,v:expand(D(e,v)*(x-v)+e.subs(x,v));nor=lambda e,v:expand(-(x-v)/D(e,v)+e.subs(x,v))
flat=lambda e,g=0:sorted((s,e.subs(x,s)) for s in solve(diff(e,x)-g,x))
e=x**2-3*x+1;assert e.subs(x,4)==5 and D(e,4)==5 and D(x**3-5*x,-1)==-2 and flat(x**2+2*x-3,6)==[(2,5)] and flat(x**3-12*x)==[(-2,16),(2,-16)]
assert tan(x**2,2)==4*x-4 and tan(x**2-4*x+5,3)==2*x-4 and expand(2*tan(6/x,2)+3*x)==12
assert expand(2*nor(x**2,1)+x)==3 and nor(x**3-2*x,1)==-x and nor(x**2-3*x+4,2)==4-x and (x**2-3*x+4).subs(x,2)==2
assert solve(D(a*x**2-5*x,2)-7)==[3];c=x**2+p*x+q;s=solve([c.subs(x,1)-2,D(c,1)-5]);assert s=={p:3,q:-2} and tan(c.subs(s),1)==5*x-3
w=x**2/10-2*x+10;assert D(w,0)==-2 and D(w,8)==R('-.4')
# practice
assert D(x**2+4*x,1)==6 and D(2*x**3-x,2)==23 and D(5-3*x**2,-2)==12 and D(8/x,2)==-2 and flat(x**2-6*x,2)==[(4,-8)] and flat(x**2-8*x+3)==[(4,-13)] and flat(x**3-3*x)==[(-1,2),(1,-2)]
assert tan(x**2,3)==6*x-9 and tan(x**2+x,1)==3*x-1 and tan(x**3-4*x,2)==8*x-16 and expand(4*nor(x**2,2)+x)==18 and nor(x**2-5*x+6,3)==3-x and nor(2*x**2-3*x,1)==-x
assert solve(D(a*x**3-2*x,1)-13)==[5] and 2*5==10;g=x**2-2*x-8;assert g.subs(x,4)==0 and tan(g,4)==6*x-24 and expand(6*nor(g,4)+x)==4
c=a*x**2+b*x;assert solve([c.subs(x,1)-1,D(c,1)-4])=={a:3,b:-2} and D(3*x**2-7*x,R(7,3))==7
print('ok')
