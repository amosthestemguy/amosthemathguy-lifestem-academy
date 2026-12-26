from _c0104 import *
t=T('03-99'); P,M=t.P,t.M; x,a=symbols('x a')
M(1,sum(20%d==0 for d in range(1,21)));M(2,r'\{3,6,7\}');assert set(range(1,9))-{1,2,5}-{2,4,5,8}=={3,6,7};M(3,2**5);M(4,21+17-30);M(5,26+19-35);M(6,14+12+10-5-4-3+2);M(7,6-2);M(8,'Some eggs are not fresh');M(9,'$p$ T, $q$ F');M(10,9-2);M(11,solve(x+9)[0]);M(12,solve(4*x-3-21)[0])
s=solve(57-x+x/2-55)[0];P(13,s,30-s,30-x,27-x,x/2)
s=solve(42+38+35-14-12-11+x-84)[0];P(14,s,42-14-12+s,14+12+11-3*s);assert min(42-26+s,38-25+s,35-23+s,14-s,12-s,11-s)>=0
P(15,'False: 6','True','(c) False');assert 6%2==0 and 6%4;f=lambda a,b:a+b-3*a*b;P(16,f(2,-1),0,solve(f(2,x))[0],Rational(1,3));assert solve(f(a,x),x)[0].subs(a,2)==Rational(2,5) and denom(together(solve(f(a,x),x)[0])).subs(a,Rational(1,3))==0;t.done()
