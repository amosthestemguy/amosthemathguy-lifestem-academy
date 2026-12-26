from sympy import *
t,k=symbols('t k');R=Rational
v=lambda s,T,n=1:diff(s,t,n).subs(t,T);rest=lambda s,n=1:[r for r in solve(diff(s,t,n)) if r>=0]
assert v(pi*t**2,5)==10*pi and v(t**3,4)==48 and v(200-12*t+t**2,2)==-8 and v(t**2+3*t,2)==7 and 7*2-4==(4+6)
s=t**3-6*t**2+9*t;assert v(s,4)==9 and v(s,4,2)==12 and rest(s)==[1,3];s=2*t**3-5*t;assert v(s,0)==-5 and v(s,0,2)==0
s=24*t-2*t**2;assert rest(s)==[6] and s.subs(t,6)==72
w=t**2-6*t+5;assert solve(w)==[1,5] and diff(w,t).subs(t,1)==-4
h=20*t-5*t**2;assert v(h,0)==20 and rest(h)==[2] and h.subs(t,2)==20 and solve(h)==[0,4] and v(h,4)==-20
P=60*t-t**2/2;assert v(P,40)==20 and v(P,70)==-10 and rest(P)==[60]
s=t**3-3*t**2-9*t+5;assert rest(s)==[3] and v(s,3,2)==12 and rest(s,2)==[1]
h=6*t**2-t**3/3;assert rest(h,2)==[6] and v(h,6)==36 and v(h,6,3)<0
assert v(pi*t**2,3)==6*pi and v(R(4,3)*pi*t**3,2)==16*pi and v(5000+200*t+10*t**2,5)==300 and v(4*t**2,3)==24 and v(t**2-8*t,1)==-6 and (v(5*t**2+2*t,2),v(5*t**2+2*t,2,2))==(22,10) and (v(t**3-2*t**2,3),v(t**3-2*t**2,3,2))==(15,14)
assert rest(t**2-10*t+3)==[5] and rest(t**3-9*t**2+24*t)==[2,4] and rest(3*t**2-12*t)==[2]
h=30*t-5*t**2;assert rest(h)==[3] and h.subs(t,3)==45 and v(h,6)==-30 and h.subs(t,6)==0;s=18*t-R(3,2)*t**2;assert rest(s)==[6] and s.subs(t,6)==54
assert v(80*t-2*t**2,15)==20 and solve(v(t**3+k*t**2,4))==[-6];s=2*t**3-15*t**2+36*t;assert rest(s)==[2,3] and [v(s,i,2) for i in(2,3)]==[-6,6] and v(t**3-t**2+6,2,2)==10
print('ok')
