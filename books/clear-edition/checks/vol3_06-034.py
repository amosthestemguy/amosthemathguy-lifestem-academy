from sympy import *
t=symbols('t',real=True)
def curve(r,F): assert simplify(F(r*cos(t),r*sin(t)))==0
curve(6*sin(t),lambda x,y:x**2+(y-3)**2-9);curve(4*cos(t),lambda x,y:(x-2)**2+y**2-4);curve(4*sec(t),lambda x,y:x-4);curve(3,lambda x,y:x**2+y**2-9)
curve(8*cos(t),lambda x,y:(x-4)**2+y**2-16);curve(2*sin(t),lambda x,y:x**2+(y-1)**2-1);curve(5*csc(t),lambda x,y:y-5);curve(-2*sec(t),lambda x,y:x+2)
assert tan(pi/4)==1 and tan(pi/3)==sqrt(3)
r=lambda a:3+3*cos(a)
assert [r(a) for a in(0,pi/3,pi/2,2*pi/3,pi)]==[6,Rational(9,2),3,Rational(3,2),0]
z=lambda e:solveset(e,t,Interval.Ropen(0,2*pi))
assert z(2+4*cos(t))=={2*pi/3,4*pi/3} and z(2+4*sin(t))=={7*pi/6,11*pi/6}
assert 2+4==6 and 3+2*sin(pi/2)==5 and 3+2*sin(3*pi/2)==1 and 2+2*sin(pi/2)==4 and 2*pi==(2*t).subs(t,pi)
# petals = number of different points where |r| is largest (counted from the curve itself)
def petals(f,n):
    P=set()
    for k in range(4*n):
        for a in(k*pi/(2*n),):
            if abs(f(a))==1: P.add((simplify(f(a)*cos(a)),simplify(f(a)*sin(a))))
    return len(P)
assert [petals(lambda a:cos(3*a),3),petals(lambda a:sin(2*a),2),petals(lambda a:cos(4*a),4),petals(lambda a:sin(3*a),3),petals(lambda a:sin(4*a),4),petals(lambda a:cos(5*a),5),petals(lambda a:cos(2*a),2)]==[3,4,8,3,8,5,4]
assert [round(float(k*pi),1) for k in range(5)]==[0,3.1,6.3,9.4,12.6]
# picture problem 16: 4 petals of length 4, tips on the axes -> r=4cos2t
# names (limacon types): 5>2 no loop; 1<3 loop; 1=1 cardioid
# added examples
import math as _m
for _t in(.3,1,2.2,4):
    _r=-6*_m.cos(_t); assert abs((_r*_m.cos(_t)+3)**2+(_r*_m.sin(_t))**2-9)<1e-9
assert round(max(4-4*_m.sin(k*_m.pi/180) for k in range(360)),9)==8==round(4-4*_m.sin(1.5*_m.pi),9)
assert len({(round(_v*_m.cos(_h),6),round(_v*_m.sin(_h),6)) for _h,_v in((_m.pi*(2*k+1)/12,2*_m.sin(6*_m.pi*(2*k+1)/12)) for k in range(12))})==12
