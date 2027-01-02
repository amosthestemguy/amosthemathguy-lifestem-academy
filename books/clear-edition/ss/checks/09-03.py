from math import *
from sympy import symbols,solve
x=symbols('x');ch=lambda r,d:2*sqrt(r*r-d*d);ds=lambda r,c:sqrt(r*r-c*c/4);an=lambda r,t:2*r*sin(radians(t/2));q=lambda a,b,c:sorted(solve(x*(c-x)-a*b))
n=lambda a,b:abs(a-b)<1e-9
# examples
assert ch(13,5)==24 and ds(10,16)==6 and hypot(5,12)==13 and round(ch(7,3),1)==12.6
assert n(an(8,60),8) and round(an(10,120),1)==17.3 and round(an(6,90),1)==8.5 and round(2*degrees(asin(.6)),1)==73.7
assert 4*6/3==8 and 5*8/4==10 and q(3,12,13)==[4,9] and (8+12*12/8)/2==13 and ds(5,6)==4 and ds(5,8)==3
for c,r,pts in(((1,2.309),5.507,[(-4,0),(6,0),(-1.5,-2.598),(4,6.928)]),((1.5,2.598),7,[(-5,0),(8,0),(-2,-3.464),(5,8.66)])): # pictures to scale
    assert all(abs(dist(c,p)-r)<2e-3 for p in pts)
assert (10+20*20/10)/2==25
# practice
assert ch(5,3)==8 and ch(17,8)==30 and ds(15,24)==9 and ds(25,14)==24 and hypot(9,12)==15 and round(ch(9,4),1)==16.1
assert n(an(12,60),12) and round(an(5,90),1)==7.1 and round(an(20,100),1)==30.6 and n(2*degrees(asin(.5)),60)
assert 2*9/3==6 and 7*6/3==14 and q(4,10,14)==[4,10] and q(4,6,11)==[3,8] and (4+64/4)/2==10
assert ds(13,10)+ds(13,24)==17 and ds(10,12)-ds(10,16)==2 and n(6/cos(radians(60)),12)
