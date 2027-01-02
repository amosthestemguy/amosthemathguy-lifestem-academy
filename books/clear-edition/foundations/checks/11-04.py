from _g11 import *
t=T('topics/11-04'); t.ex(1,'scalene'); assert 180-40-40==100; t.ex(2,'obtuse isosceles',100); t.ex(3,180-50-60); t.ex(4,180-90-35); t.ex(5,F(180-40,2)); t.ex(6,60)
x=solve(lambda x:x+10+2*x+50-180); t.ex(7,x,x+10,2*x); t.ex(8,*[180*k//9 for k in(2,3,4)]); t.ex(9,180-45-65,45+65)
x=solve(lambda x:x+2*x-20-130); t.ex(10,x,2*x-20); t.ex(11,90-35); t.world(F(180-110,2))
y=solve(lambda x:4*x+40-180); b=solve(lambda b:2*b+b+b+20-180); a=F(180,5)
t.ans(['equilateral',kind(130),'right isosceles',180-25-115,180-90-52,180-64-58,180-2*65,solve(lambda x:45+x-115),F(180-100,2),[30*k for k in(1,2,3)],[y,max(y+10,2*y,y+30)],[2*a,2*a,a],[2*b,b,b+20],90-28,90-62,[95,90,95+90,180]])
