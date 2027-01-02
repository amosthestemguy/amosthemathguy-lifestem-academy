from math import *
r=lambda v:round(v+1e-9,1)
def cross(p,a,q,b): # points a from p and b from q
    d=dist(p,q);t=(a*a-b*b+d*d)/(2*d);h=sqrt(a*a-t*t);u=((q[0]-p[0])/d,(q[1]-p[1])/d)
    return [(p[0]+t*u[0]-s*h*u[1],p[1]+t*u[1]+s*h*u[0]) for s in(1,-1)]
pol=lambda R,a:(R*cos(radians(a)),R*sin(radians(a)))
def circ(a,b,c): s=(a+b+c)/2;K=sqrt(s*(s-a)*(s-b)*(s-c));return a*b*c/4/K,K/s
# examples: 1-3 are the standard constructions (coordinates of the pictures checked here)
assert abs(dist((0,0),(3,2.646))-4)<1e-3 and abs(dist((3,0),pol(4.598,30))-2.5)<1e-3
D=pol(5,60);assert r(dist((7,0),D))==6.2
assert hypot(4,3)==5
D=pol(4,60);C=(D[0]+5,D[1]);assert abs(dist((9,0),C)-4)<1e-9
C=max(cross((7,0),5,(0,4),6));assert abs(C[0]-5.934)<1e-3 and abs(C[1]-4.885)<1e-3 and r(hypot(*C))==7.7
R,i=circ(6,8,10);assert abs(R-5)<1e-9 and abs(i-2)<1e-9
assert dist((6.4,4.8),(0,0))==8 and abs(dist((6.4,4.8),(10,0))-6)<1e-9
assert sqrt(25-9)==4 and abs(dist((1.8,2.4),(0,0))-3)<1e-9 and abs(dist((1.8,2.4),(2.5,0))-2.5)<1e-9
assert sqrt(25-16)==3 and hypot(4,3)==5 and abs(5*sin(radians(30))-2.5)<1e-9
X=max(cross((0,0),6,(10,0),8),key=lambda p:p[1]);assert abs(X[0]-3.6)<1e-9 and abs(X[1]-4.8)<1e-9
assert sqrt(169-25)==12
# practice
assert hypot(8,6)==10 and r(hypot(7,4))==8.1 and r(dist((5,0),pol(5,60)))==5 and r(dist((8,0),pol(5,60)))==7 and r(hypot(5,3))==5.8
D=pol(6,60);assert abs(dist((10,0),(D[0]+4,D[1]))-6)<1e-9
assert r(7*sin(radians(60))/sin(radians(75)))==6.3 and r(sqrt(25-9)+sqrt(49-9))==10.3
assert abs(circ(5,12,13)[0]-6.5)<1e-9 and r(circ(6,6,6)[1])==1.7 and r(circ(6,6,6)[0])==3.5 and sqrt(6.5**2-2.5**2)==6
assert r(5*sin(radians(45)))==3.5 and r(hypot(5,4))==6.4
# 16: two lines 2 cm from l each meet the 5 cm circle twice: 4 points
AC=dist((9,0),pol(7,60));assert r(AC)==8.2 and r(AC/2/sin(radians(60)))==4.7
assert r(dist(*cross((0,0),5,(7,0),5)))==7.1
