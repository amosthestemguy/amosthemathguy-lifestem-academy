from sympy import *
P=Point;rr=lambda a,b,c:Rational(a+b-c,2);d=lambda a,b,t:sqrt(a*a+b*b-2*a*b*cos(rad(t)))
assert 340/2==170 and Triangle(P(0,0),P(8,0),P(0,6)).circumcenter==P(4,3) and Triangle(P(0,0),P(8,0),P(0,6)).circumradius==5 and 81+144==225 and rr(9,12,15)==3
T=Triangle(P(0,0),P(10,0),P(0,24));assert 2*112==224 and 36/2==18 and (T.circumcenter,T.circumradius)==(P(5,12),13)
assert 64+225==289 and rr(8,15,17)==3 and Triangle(P(0,0),P(12,0),P(6,9)).centroid==P(6,3) and Rational(2,3)*18==12
assert (65-40,65+40)==(25,105) and not 25<24 and (300-120,300+120)==(180,420)
assert N(d(6,4,140))>N(d(6,4,125)) and (2*30,5*30)==(60,150) and N(d(3,4,150))>N(d(3,4,60))
