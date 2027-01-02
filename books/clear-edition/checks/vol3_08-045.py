from sympy import *
x=symbols('x'); D=lambda a,b:abs(a-b); S=lambda e:solve(e,x)[0]
assert [D(-2,6),D(-3,4),D(-7,-2),D(-3,4),D(4,9),D(-6,-1),D(-1,4)]==[8,7,5,7,5,5,5]
assert 5+7==12 and 20-8==12
def part(p,q,w):
    v=S(p+q-w); a,b=p.subs(x,v),q.subs(x,v); assert a+b==w and a>0 and b>0; return v,a,b
def mid(p,q):
    v=S(p-q); a=p.subs(x,v); assert a==q.subs(x,v)>0; return v,2*a
assert part(3*x-1,2*x+4,23)==(4,11,12) and part(2*x+10,x-4,21)==(5,20,1)
assert Rational(3+11,2)==7 and mid(5*x-2,3*x+8)==(5,46) and mid(3*x-4,x+10)==(7,34)
# practice
assert D(-4,5)==9 and D(-9,-2)==7 and D(-5,1)==6==D(1,7) and 12+9==21 and 26-11==15
assert part(4*x,2*x+6,36)==(5,20,16) and part(2*x+1,3*x-4,37)==(8,17,20) and part(4*x,x+3,28)[:2]==(5,20)
assert 30/2==15 and (-6+10)/2==2 and mid(5*x-3,2*x+9)==(4,34) and mid(6*x+1,4*x+15)==(7,86)
a,b,c=symbols('a b c'); assert solve([a+b-24,b+c-30,a+b+c-40],[a,b,c])=={a:10,b:14,c:16}
# added examples
assert abs(-5-3)==8 and 39==3*13 and 39+13==52 and (-1+9)/2==4
