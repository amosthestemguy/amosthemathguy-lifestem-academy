# Angles are measured on the circle itself: points at the polar angles used in the pictures.
from math import *
p=lambda a,r=1:(r*cos(radians(a)),r*sin(radians(a)));O=(0,0)
def an(A,V,B):
    u,v=(A[0]-V[0],A[1]-V[1]),(B[0]-V[0],B[1]-V[1]);return round(degrees(acos((u[0]*v[0]+u[1]*v[1])/hypot(*u)/hypot(*v))),6)
def c(**k):return {n:p(a) for n,a in k.items()}
P=c(A=205,B=335,C=105);assert an(P['A'],O,P['B'])==130 and an(P['A'],P['C'],P['B'])==65
P=c(A=230,B=310,C=75);assert an(P['A'],P['C'],P['B'])==40 and an(P['A'],O,P['B'])==80
P=c(A=200,B=340,C=270);assert an(P['A'],P['C'],P['B'])==110 and an(P['A'],O,P['B'])==140
P=c(A=180,B=0,C=70);assert an(P['B'],P['A'],P['C'])==35 and an(P['A'],P['B'],P['C'])==55 and an(P['A'],P['C'],P['B'])==90
P=c(A=180,B=0,C=56);assert an(P['B'],P['A'],P['C'])==28 and an(P['A'],P['B'],P['C'])==62 and an(P['B'],O,P['C'])==56
P=c(A=228,B=312,C=55,D=130);assert an(P['A'],P['D'],P['B'])==an(P['A'],P['C'],P['B'])==42
P=c(B=235,C=305,D=35,A=135);assert an(P['B'],P['A'],P['C'])==35==an(P['B'],P['D'],P['C']) and an(P['A'],P['C'],P['D'])==50
P=c(P=200,Q=300,R=0,S=80);assert [an(P[a],P[b],P[d]) for a,b,d in('QPS','PQR','QRS','RSP')]==[70,100,110,80]
P=c(A=140,B=230,C=310,D=40);assert an(P['B'],P['A'],P['D'])==85 and an(P['B'],P['C'],P['D'])==95
P=c(A=95,B=200,C=275,D=340);assert an(P['B'],O,P['D'])==140 and an(P['B'],P['A'],P['D'])==70 and an(P['B'],P['C'],P['D'])==110
assert 13**2-5**2==12**2
A,B,Q=p(65),p(-65),(1/cos(radians(65)),0);assert an(A,Q,B)==50 and an(A,O,B)==130 and an(O,A,B)==25 and an(O,A,Q)==90 and abs(Q[0]*1.9-4.496)<1e-3
T=p(270);R,L=(1,-1),(-1,-1)
A,B=p(140),p(34);assert an(R,T,B)==62==an(T,A,B)
A,B=p(170),p(26);assert [an(R,T,B),an(A,B,T),an(A,T,B),an(L,T,A),an(T,A,B)]==[58,50,72,50,58]
assert 96/2==48
# Example 3 is a proof: exterior angle = sum of the two opposite interior angles, checked by hand.
# practice
assert 100/2==50 and 37*2==74 and 90-41==49 and 180-85==95 and 180/3==60 and hypot(8,6)==10 and hypot(15,8)==17
P=c(A=215,B=325,C=80);assert an(P['A'],O,P['B'])==110 and an(P['A'],P['C'],P['B'])==55
P=c(A=228,B=306,C=44,D=142);assert an(P['A'],P['D'],P['B'])==39==an(P['A'],P['C'],P['B']) and an(P['B'],P['D'],P['C'])==49==an(P['C'],P['B'],P['D'])
P=c(A=150,B=236,C=320,D=34);assert [an(P[a],P[b],P[d]) for a,b,d in('BAD','ABC','BCD','CDA')]==[79,95,101,85]
A,B=p(150),p(40);assert [an(R,T,B),an(T,A,B),an(L,T,A),an(A,B,T)]==[65,65,60,60]
assert 360-2*124==112 and 180-112==68 and 90-57==33 and 2*33==66
x=(180-30)/5;assert x==30 and 180-(x+50)==100 and (180-72)/2==54 and 180-118==62 and 90-62==28
