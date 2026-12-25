from fractions import Fraction as F
L=lambda p,q:((m:=F(q[1]-p[1])/(q[0]-p[0])),p[1]-m*p[0]); inp=lambda m,b,y:(F(y)-b)/m
assert -15*12+480==300 and inp(-15,480,0)==32 and L((3,11),(9,23))==(2,5) and 2*15+5==35 and 2*22-10==34 and 41-(2*24-10)==3
assert 22*12+35==299 and inp(-1500,30000,0)==20 and inp(25,400,1000)==24
m,b=L((0,20),(30,65)); assert (m,b)==(F(3,2),20) and inp(m,b,95)==50
assert L((2,14),(5,20))[1]==10 and F(80-50)/(F('.4')-F('.25'))==200 and 80+F('.25')*300<50+F('.4')*300 and inp(12,-300,0)==25 and inp(F('-2.5'),30,10)==8
P=[(1,5),(2,8),(3,9),(4,12),(5,16)];X=3;Y=F(50,5);m=sum((a-X)*(c-Y) for a,c in P)/F(10);assert (m,Y-3*m,6*m+Y-3*m)==(F('2.6'),F('2.2'),F('17.8'))
