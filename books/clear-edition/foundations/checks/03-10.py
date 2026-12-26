from sympy import *; from readpr import check,prs
names='A l w v u a t y m x c b h F C I P R T r g s S n V p q f D k'.split(); GG=dict(zip(names,symbols(names,positive=True))); globals().update(GG)
def is_(l,r,v,ans): # putting the answer back must make the formula true
    for z in ({k:Rational(i*i+7*i+3,i+2) for i,k in enumerate(names)},{k:Rational(3*i+2,1) for i,k in enumerate(names)}):
        d={GG[k]:z[k] for k in names if GG[k]!=v}
        val=ans.subs(d); 
        assert abs(N((l-r).subs(v,val).subs(d)))<1e-9,(l,r,v)
    return True
R_=Rational
is_(A,l*w,w,A/l);is_(v,u+a*t,t,(v-u)/a);is_(y,m*x+c,x,(y-c)/m);is_(A,b*h/2,h,2*A/b);is_(F,9*C/5+32,C,5*(F-32)/9);is_(I,P*R*T/100,R,100*I/(P*T));is_(A,pi*r**2,r,sqrt(A/pi));is_(c**2,a**2+b**2,a,sqrt(c**2-b**2));is_(y,sqrt(x+3),x,y**2-3);is_(T,2*pi*sqrt(l/g),l,g*T**2/(4*pi**2));is_(a*x,b*x+c,x,c/(a-b));is_(y,(3*x+2)/(x-1),x,(y+2)/(y-3))
assert R_(5*36,9)==20 and R_(100*600,4000*3)==5 and Rational('78.5')/Rational('3.14')==25
P_=[(P,4*s,s,P/4),(A,l*b,b,A/l),(C,2*pi*r,r,C/(2*pi)),(v,u+a*t,u,v-a*t),(y,3*x-2,x,(y+2)/3),(P,2*(l+w),l,P/2-w),(S,180*(n-2),n,S/180+2),(A,P+P*R*T/100,T,100*(A-P)/(P*R)),(A,s**2,s,sqrt(A)),(V,pi*r**2*h,r,sqrt(V/(pi*h))),(p*x,q-r*x,x,q/(p+r)),(y,(x+2)/(x-3),x,(3*y+2)/(y-1)),(1/f,1/u+1/v,v,f*u/(u-f)),(D,S*T,T,D/S)]
for z in P_: is_(*z)
for yy in (6,9,12): assert sqrt((yy-5)**2)+5==yy
assert Rational(60,4)==15 and 45//15==3
z=symbols('z'); assert solve(Eq(9*z/5+32,z),z)==[-40]
check('topics/03-10',[r's=\dfrac{P}{4}',r'b=\dfrac{A}{l}',r'\dfrac{C}{2\pi}','u=v-at',r'\dfrac{y+2}{3}',r'\dfrac{P}{2}-w',r'\dfrac{S}{180}+2',r'\dfrac{100(A-P)}{PR}',r's=\sqrt{A}',r'\sqrt{\dfrac{V}{\pi h}}','(y-5)^2',r'\dfrac{q}{p+r}',r'\dfrac{3y+2}{y-1}',r'\dfrac{fu}{u-f}$; $v=15',r'\dfrac{D}{S}$; 3 h',-40])
