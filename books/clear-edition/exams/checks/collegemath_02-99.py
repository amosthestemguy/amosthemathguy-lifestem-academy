from _cm import *
from sympy import symbols,solve,Eq,S,Rational,Abs
x,y=symbols('x y',real=True);s=lambda e,v=x:sorted(solve(e,v))
P(1,s(5*x-7-2*x-11)[0]);P(2,s(3*(x-4)-2*(x+1))[0]);assert s(2*x+3-2*x+5)==[];P(3,'2x+3=2x-5');P(4,'11 and -5');assert s(Abs(x-3)-8)==[-5,11];P(5,'4 and -4');assert s(2*Abs(x)-8)==[-4,4];P(6,'|x|=-3');P(7,f'x<{s(3*x-15)[0]}');P(8,f'xle{s(-2*x-8)[0]}');assert -2*-5+6>=14
yes(9,[4-3*v>10 for v in(-3,-2,0,2)]==[1,0,0,0],-3);t=solve([x+y-9,x-y-5]);P(10,t[x]);t=solve([y-2*x+1,3*x+y-14]);P(11,t[y]);t=solve([2*x+3*y-12,4*x-3*y-6]);P(12,f'({t[x]},{t[y]})');P(13,'none');P(14,'infinitely many');yes(15,[f(4)==-1 for f in(lambda v:2*v-9,lambda v:2*v+9,lambda v:v+5,lambda v:5-v)]==[1,0,0,0],'2x-9')
assert s(x**2-5*x-14)==[-2,7];P(16,'7 and -2');assert s(x**2-6*x)==[0,6];P(17,'0 and 6');P(18,s(x+x-6-30)[0]);P(19,s(8*x+5*(40-x)-260)[0]);P(20,f'up to {round(12/.2)}')
done(exam=True)
