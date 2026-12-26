from sympy import *
x=symbols('x',real=True); I=Interval; A=Abs; s=lambda e:e if e in(S.EmptySet,) else (S.Reals if e==True else S.EmptySet if e==False else solveset(e,x,S.Reals))
o=I.open; X=lambda a,b:Union(I(-oo,a),I(b,oo)); Y=lambda a,b:Union(o(-oo,a),o(b,oo)); R=S.Reals;E=S.EmptySet
T=[(A(x)<3,o(-3,3)),(A(x-1)<=2,I(-1,3)),(A(x-3)<5,o(-2,8)),(A(2*x+5)<=9,I(-7,2)),(A(x)>=5,X(-5,5)),(A(x+2)>4,Y(-6,2)),(A(2*x+1)>=7,X(-4,3)),(3*A(x+2)-4<=11,I(-7,3)),(3*A(x-2)+1>10,Y(-1,5)),(-2*A(x+3)+5>-3,o(-7,1)),(A(x)<-1,E),(A(x)>-1,R),(A(3*x-4)+6<=2,E),
(A(x)<=4,I(-4,4)),(A(x)>3,Y(-3,3)),(A(x+1)<6,o(-7,5)),(A(x-4)<=3,I(1,7)),(A(x-2)>=5,X(-3,7)),(A(2*x-3)<7,o(-2,5)),(A(3*x+6)>9,Y(-5,1)),(A(x)-3>=1,X(-4,4)),(2*A(x-1)+3<9,o(-2,4)),(4*A(x+1)-5>=7,X(-4,2)),(-3*A(x)+8>=2,I(-2,2)),(A(5-x)<=2,I(3,7)),(A(x+9)<-2,E),(A(2*x-5)>=-3,R),(A(x/2+1)<3,o(-8,4))]
for i,(p,q) in enumerate(T): assert s(p)==q,(i,s(p),q)
# added examples: 5, 6, 10, 11
assert [s(A(4-x)<3),s(A(x-1000)<=15),s(A(x-1)>3),s(A(x/2-1)>=2)]==[o(1,7),I(985,1015),Y(-2,4),X(-2,6)]
