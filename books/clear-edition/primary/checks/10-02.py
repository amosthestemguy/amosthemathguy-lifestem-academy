from _ch09_12 import *
from sympy import symbols,expand,Integer
import re
t=T('10-02');V=symbols('a b g m n p s x y');a,b,g,m,n,p,s,x,y=V;D={str(v):v for v in V}
def P(z):# read a printed expression: 3a+5b, 4(y+2)
    z=re.sub(r'\\times','*',z);z=re.sub(r'\\dfrac\{(\w+)\}\{(\w+)\}',r'(\1/\2)',z);z=re.sub(r'(\d|\w|\))(?=[a-z(])',r'\1*',z);return eval(z,{'__builtins__':{}},D)
def E(k,v,z):assert z in t.e[k-1][1] and expand(P(z)-v)==0,(k,z);t.E.add(k)
def R(k,v,z):assert z in t.p[k-1][1] and expand(P(z)-v)==0,(k,z,t.p[k-1]);t.P.add(k)
E(1,sum([p]*6),'6p');E(2,x+5,'x+5');E(3,n+n-3,'2n-3');E(4,n/4,r'\dfrac{n}{4}');E(4,n-4,'n-4');E(5,b+g-5,'b+g-5');E(6,3*a+5*a,'8a');E(7,2*a+3+a+1,'3a+4');E(8,4*a+3*b-a+2*b,'3a+5b');E(9,7*x+4-2*x+3,'5x+7');E(10,3*(x+4),'3x+12');E(11,2*(x+5)+3*x,'5x+10');E(12,3*(x+2)+2*(x+4),'5x+14')
t.world(4*2+3)
for k,(v,z) in enumerate([(n+n+n+2,'3n+2'),(2*a+4*b,'2a+4b'),(y+7,'y+7'),(8*b,'8b'),(m-200,'m-200'),(6*x+2*x,'8x'),(9*y-4*y,'5y'),(5*a+2+3*a+6,'8a+8'),(6*m+2*n-4*m+n,'2m+3n'),(4*(y+2),'4y+8'),(5*(x+1)+2*x,'7x+5'),(3*(x+2)+2*(x+5),'5x+16'),(4*s,'4s'),((n+4)*3,'3(n+4)')],1):R(k,v,z)
assert '30' in t.p[13][1] and (6+4)*3==30
t.done()
# tile rows: touch 2n+3; ex6 3a and 5a; ex7 3a+4; ex8 3a and 5b; pr1 3n+2; pr2 2a+4b
