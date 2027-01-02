from sympy import *
R=Rational; P=lambda l,w:(2*l+2*w,l*w); T=lambda b,h:R(1,2)*b*h; C=lambda r:(2*pi*r,pi*r**2); f=lambda e:round(float(e),2); w,r=symbols('w r',positive=True)
assert P(9,5)==(28,45) and P(12,R(15,2))==(39,90) and P(7,7)==(28,49) and T(10,6)==30
t=Triangle(Point(-2,1),Point(4,1),Point(1,6)); assert abs(t.area)==15 and simplify(t.perimeter-6-2*sqrt(34))==0 and f(t.perimeter)==17.66
assert C(5)==(10*pi,25*pi) and [f(v) for v in C(5)]==[31.42,78.54] and C(7)==(14*pi,49*pi) and [f(v) for v in C(7)]==[43.98,153.94]
rc=lambda c:solve(2*pi*r-c,r)[0]; ra=lambda a:solve(pi*r**2-a,r)[0]
assert rc(20*pi)==10 and C(10)[1]==100*pi and ra(81*pi)==9 and C(9)[0]==18*pi
assert R(60,12)==5 and P(12,5)[0]==34
v=solve(2*(w+3)+2*w-44,w)[0]; assert v==R(19,2) and v*(v+3)==R(475,4)==R('118.75')
assert 12*8-10*6==36
assert P(8,5)==(26,40) and P(11,11)==(44,121) and T(12,R(15,2))==45 and T(8,6)==24==8+6+sqrt(8**2+6**2)
assert C(3)==(6*pi,9*pi) and C(9)==(18*pi,81*pi) and [f(v) for v in C(9)]==[56.55,254.47]
assert rc(16*pi)==8 and C(8)[1]==64*pi and C(ra(36*pi))[0]==12*pi and P(R(91,7),7)==(40,91) and R(2*54,12)==9
assert sorted(solve(w*(17-w)-60,w))==[5,12] and P(12,5)==(34,60)
t=Triangle(Point(-3,-1),Point(5,-1),Point(5,5)); assert abs(t.area)==24==t.perimeter
assert f(100-25*pi)==21.46 and C(6)[1]/2==18*pi
# added examples
assert .5*14*5==35 and (8/2)**2==16 and 5*4*30==600
