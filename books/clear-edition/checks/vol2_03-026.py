from sympy import *
x=symbols('x',real=True); r=Rational; I=Interval; s=lambda e:solveset(e,x,S.Reals)
A=lambda *e:Intersection(*map(s,e)); O=lambda a,b:Union(s(a),s(b)); N=lambda c:I(c,oo); M=lambda c:I(-oo,c)
o=I.open;lo=I.Lopen;ro=I.Ropen;R=S.Reals
T=[(A(1<x+3,x+3<7),o(-2,4)),(A(-6<=2*x,2*x<=10),I(-3,5)),(A(-3<=2*x+5,2*x+5<11),ro(-4,3)),(A(5<1-2*x,1-2*x<=9),ro(-4,-2)),(A(-4<=3-2*x,3-2*x<9),lo(-3,r(7,2))),
(A(2*x-1>5,x-3<=4),lo(3,7)),(A(x+1>-4,3*x>-6),o(-2,oo)),(A(x+5<3,2*x>2),S.EmptySet),
(O(x-4<-6,3*x>=9),Union(o(-oo,-2),N(3))),(O(2*x+1<5,3*x-2>10),Union(o(-oo,2),o(4,oo))),(O(-2*x>=10,x+6>7),Union(M(-5),o(1,oo))),(O(2*x>4,x+3<8),R),
(A(-1<x-4,x-4<=2),lo(3,6)),(A(-8<=4*x,4*x<12),ro(-2,3)),(A(-3<=x+2,x+2<5),ro(-5,3)),(A(-7<3*x-1,3*x-1<8),o(-2,3)),(A(-8<-2*x,-2*x<=6),ro(-3,4)),(A(1<=7-3*x,7-3*x<=10),I(-1,2)),
(A(x+2>1,2*x<=8),lo(-1,4)),(A(3*x+1>=-5,x-6<-1),ro(-2,5)),(A(x-1<4,5*x<10),o(-oo,2)),(A(x>6,x+3<5),S.EmptySet),(O(3*x<=-6,x-1>1),Union(M(-2),o(2,oo))),(O(2*x+1<=-3,x-2>1),Union(M(-2),o(3,oo))),
(O(4-x>7,5*x>=20),Union(o(-oo,-3),N(4))),(O(x+4>1,2*x<8),R),(A(-1<(x+3)/2,(x+3)/2<=4),lo(-5,5))]
for i,(p,q) in enumerate(T): assert p==q,(i,p,q)
# added examples: 6, 7, 8, 12
assert A(-2<=(x-1)/3,(x-1)/3<1)==ro(-5,4) and A(2<x+5,x+5<9)==o(-3,4) and A(68<=r(9,5)*x+32,r(9,5)*x+32<=77)==I(20,25) and A(3*x-2>=4,5-x>0)==ro(2,5)
