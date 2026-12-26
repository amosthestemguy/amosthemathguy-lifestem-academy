# Tests the formulas in reference/advanced.py. Stops with an error if one is wrong.
from sympy import *
import random,itertools
a,b,c,d,e,f,g,h,k,x,y,t,A,B,m,n,r=symbols('a b c d e f g h k x y t A B m n r')
p,q=symbols('p q',positive=True);N=0
def eq(L,R,**lim):
    global N;N+=1;D=L-R;s=sorted(D.free_symbols,key=str) if hasattr(D,'free_symbols') else []
    for _ in range(4):
        v=complex(N_(D.subs({z:Rational(random.randint(11,29),20) for z in s}))) if s else complex(N_(D));assert abs(v)<1e-8,(L,R,v)
N_=lambda z:z.evalf(20) if hasattr(z,'evalf') else z
for s in(1,-1):
    eq((a+s*b)**2,a**2+2*s*a*b+b**2);eq((a+s*b)**3,a**3+3*s*a**2*b+3*a*b**2+s*b**3);eq(a**3+s*b**3,(a+s*b)*(a**2-s*a*b+b**2))
    eq(sin(A+s*B),sin(A)*cos(B)+s*cos(A)*sin(B));eq(cos(A+s*B),cos(A)*cos(B)-s*sin(A)*sin(B));eq(tan(A+s*B),(tan(A)+s*tan(B))/(1-s*tan(A)*tan(B)))
    z=(-b+s*sqrt(b**2-4*a*c))/(2*a);eq(a*z**2+b*z+c,Integer(0))
eq(a**2-b**2,(a-b)*(a+b));eq(x**2+b*x+(b/2)**2,(x+b/2)**2);eq(1/(a+sqrt(b)),(a-sqrt(b))/(a**2-b))
eq((a+b*I)*(c+d*I),(a*c-b*d)+(a*d+b*c)*I);eq((a+b*I)*(a-b*I),a**2+b**2);eq((cos(t)+I*sin(t))**5,cos(5*t)+I*sin(5*t));eq(exp(I*pi)+1,Integer(0));eq(exp(I*t),cos(t)+I*sin(t));assert I**3==-I and I**4==1
eq(sin(t)**2+cos(t)**2,Integer(1));eq(1+tan(t)**2,sec(t)**2);eq(1+cot(t)**2,csc(t)**2);eq(sin(2*t),2*sin(t)*cos(t));eq(tan(2*t),2*tan(t)/(1-tan(t)**2))
for z in(cos(t)**2-sin(t)**2,2*cos(t)**2-1,1-2*sin(t)**2):eq(cos(2*t),z)
eq(sin(t/2),sqrt((1-cos(t))/2));eq(cos(t/2),sqrt((1+cos(t))/2));eq(sin(pi/2-t),cos(t))
eq(sin(A)*cos(B),(sin(A+B)+sin(A-B))/2);eq(cos(A)*cos(B),(cos(A-B)+cos(A+B))/2);eq(sin(A)*sin(B),(cos(A-B)-cos(A+B))/2);eq(sin(A)+sin(B),2*sin((A+B)/2)*cos((A-B)/2));eq(cos(A)+cos(B),2*cos((A+B)/2)*cos((A-B)/2))
M=Matrix([[a,b],[c,d]]);M3=Matrix([[a,b,c],[d,e,f],[g,h,k]]);eq(M3.det(),a*(e*k-f*h)-b*(d*k-f*g)+c*(d*h-e*g))
P=M*Matrix([[e,f],[g,h]]);[eq(u,v) for u,v in zip(P,[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h])]
X=(e*d-b*f)/(a*d-b*c);Y=(a*f-e*c)/(a*d-b*c);M0={a:2,b:3,c:5,d:11,e:7,f:4};assert (a*X+b*Y-e).subs(M0)==0 and (c*X+d*Y-f).subs(M0)==0;assert (M*Matrix([[d,-b],[-c,a]])/(a*d-b*c)).subs(M0)==eye(2);N+=2
for j in range(1,9):
    assert sum(range(1,j+1))==j*(j+1)//2 and sum(i*i for i in range(1,j+1))==j*(j+1)*(2*j+1)//6
    assert sum(4+3*i for i in range(j))==Rational(j,2)*(4+4+3*(j-1)) and sum(5*2**i for i in range(j))==5*(1-2**j)//(1-2)
    assert expand((a+b)**j)==expand(sum(binomial(j,i)*a**(j-i)*b**i for i in range(j+1)));assert abs(sum(binomial(j,i)*Rational(1,3)**i*Rational(2,3)**(j-i) for i in range(j+1))-1)==0;N+=5
assert len(list(itertools.permutations(range(6),3)))==factorial(6)/factorial(3) and len(list(itertools.combinations(range(6),3)))==factorial(6)/factorial(3)**2;N+=2
eq(log(x,b),ln(x)/ln(b));eq(exp(r*(ln(2)/r)),Integer(2))
# geometry with a real triangle
P1,P2,P3=Point(0,0),Point(7,1),Point(2,6);T=Triangle(P1,P2,P3);aa,bb,cc=P2.distance(P3),P1.distance(P3),P1.distance(P2);C=T.angles[P3];Aa=T.angles[P1];s=(aa+bb+cc)/2;ar=abs(T.area)
eq(sqrt(s*(s-aa)*(s-bb)*(s-cc)),ar);eq(aa*bb*sin(C)/2,ar);eq(cc**2,aa**2+bb**2-2*aa*bb*cos(C));eq(aa/sin(Aa),cc/sin(C))
G=T.centroid;mid=P2.midpoint(P3);eq(P1.distance(G),2*P1.distance(mid)/3)
L=Line(P1,P2);co=L.coefficients;eq(L.distance(P3),abs(co[0]*2+co[1]*6+co[2])/sqrt(co[0]**2+co[1]**2))
R=Point((3*0+2*7)/Integer(5),(3*0+2*1)/Integer(5));eq(P1.distance(R)/R.distance(P2),Rational(2,3))   # m:n = 2:3
for u,v,w in((3,4,5),(5,12,13),(8,15,17),(7,24,25)):assert u*u+v*v==w*w;N+=1
# right triangle 3-4-5: altitude
eq((Rational(12,5))**2,Rational(9,5)*Rational(16,5))
# circle: chords, secants, tangent through points
def circ(X0,ang):   # distances from X0 to the unit circle along a line
    z=symbols('z');return solve((X0[0]+z*cos(ang))**2+(X0[1]+z*sin(ang))**2-1,z)
for X0 in((Rational(1,3),Rational(1,5)),(Integer(2),Integer(0))):
    w=[u for u in (circ(X0,pi+an if X0[0]>1 else an) for an in(Rational(1,10),Rational(-1,5)))];eq(w[0][0]*w[0][1],w[1][0]*w[1][1])
    if X0[0]>1:eq(w[0][0]*w[0][1],Integer(3))   # tangent squared = 2^2-1
# solids by integration; polygon and sector
z=symbols('z');eq(integrate(pi*(p*z/q)**2,(z,0,q)),pi*p**2*q/3);eq(integrate(pi*(p**2-z**2),(z,-p,p)),4*pi*p**3/3);eq(integrate(z*t,(z,0,p)),p**2*t/2)
eq(sqrt(3)/4*p**2,p*p*sin(pi/3)/2)
for V,E,F in((8,12,6),(4,6,4),(5,8,5),(12,30,20)):assert V-E+F==2;N+=1
# turns, vectors, parabola and conic foci
rot=lambda v,an:Matrix([[cos(an),-sin(an)],[sin(an),cos(an)]])*Matrix(v)
assert list(rot([x,y],pi/2))==[-y,x] and list(rot([x,y],pi))==[-x,-y] and list(rot([x,y],3*pi/2))==[y,-x];N+=3
eq(a*c+b*d,sqrt(a*a+b*b)*sqrt(c*c+d*d)*cos(atan2(b,a)-atan2(d,c)))
eq(sqrt(x**2+(x**2/(4*p)-p)**2),x**2/(4*p)+p)
u=Rational(7,10);cf=4;eq(sqrt((5*cos(u)-cf)**2+(3*sin(u))**2)+sqrt((5*cos(u)+cf)**2+(3*sin(u))**2),Integer(10))
cf=5;eq(sqrt((4*sec(u)+cf)**2+(3*tan(u))**2)-sqrt((4*sec(u)-cf)**2+(3*tan(u))**2),Integer(8))
# statistics and calculus
D=[2,4,4,4,5,5,7,9];mu=Rational(sum(D),8);assert sqrt(sum((v-mu)**2 for v in D)/8)==2;N+=1
from sympy.stats import Normal,P as Pr
Z=Normal('Z',0,1);assert [round(float(erf(j/sqrt(2)))*100,1) for j in(1,2,3)]==[68.3,95.4,99.7];N+=1
eq(diff(x**n,x),n*x**(n-1));F1,G1=sin(x),x**2+1;eq(diff(F1*G1,x),diff(F1,x)*G1+F1*diff(G1,x));eq(diff(F1/G1,x),(diff(F1,x)*G1-F1*diff(G1,x))/G1**2);eq(diff(sin(G1),x),cos(G1)*2*x)
eq(diff(x**(n+1)/(n+1),x),x**n);eq(diff(cos(x),x),-sin(x));eq(diff(ln(x),x),1/x);eq(diff(-cos(x),x),sin(x));eq(integrate(x**2,(x,1,3)),Rational(26,3))
i=Rational(3,100);assert sum(50*(1+i)**j for j in range(12))==50*((1+i)**12-1)/i;R=1000*i/(1-(1+i)**-12);bal=Integer(1000)
for _ in range(12):bal=bal*(1+i)-R
assert bal==0;N+=2
u,v=symbols('u v');vv=u+a*t;eq(integrate(u+a*z,(z,0,t)),u*t+a*t**2/2);eq(vv**2,u**2+2*a*(u*t+a*t**2/2));eq(Rational(9,5)*100+32,Integer(212))
print(N,'formula checks passed')
