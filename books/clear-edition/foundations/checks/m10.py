from _c10 import *
ex,pr=load('10','missions'); assert (len(ex),len(pr))==(2,9); x,y,t=symbols('x y t'); s=lambda *e:solve(e,[x,y])
assert s(x+y-19,x-y-5)=={x:12,y:7} and solve(x*(x+20)-2400)==[-60,40]
assert s(x+y-30,y-4*x)=={x:6,y:24} and s(x+y-500,12*x+5*y-4250)=={x:250,y:250}
assert s(2*x+3*y-13,4*x+y-16)=={x:Rational(7,2),y:2} and expand((x+2)*(x+5))==x**2+7*x+10
A=expand((105+2*x)*(68+2*x)); assert A==4*x**2+346*x+7140 and A.subs(x,2)==7848==109*72
assert 45**2-5**2==50*40==2000 and solve(x*(x+7)-60)==[-12,5]
assert solve(15*t-5*t**2)==[0,3] and solve(15*t-5*t**2-10)==[1,2] and solve(8*x-300-2*x)==[50]; print('ok')
