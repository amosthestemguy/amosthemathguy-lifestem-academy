from fractions import Fraction as F
q=lambda x,y:'x-axis' if y==0 else 'y-axis' if x==0 else {(1,1):'I',(0,1):'II',(0,0):'III',(1,0):'IV'}[(x>0,y>0)]
assert [q(*p) for p in((3,-4),(-7,2),(-2,-5),(0,6),(5,0),(3,-2),(-4,5),(0,-3),(-5,-1),(4,0))]==['IV','II','III','y-axis','x-axis','IV','II','y-axis','III','x-axis']
assert [q(*p) for p in((-6,-1),(5,-2),(-4,0))]==['III','IV','x-axis']
mv=lambda p,a,b:(p[0]+a,p[1]+b); rx=lambda p:(p[0],-p[1]); ry=lambda p:(-p[0],p[1])
assert mv((1,1),3,-2)==(4,-1) and mv((3,4),-5,0)==(-2,4) and rx((2,3))==(2,-3) and ry((-5,1))==(5,1)
assert mv((-2,3),4,-5)==(2,-2) and rx((-4,-3))==(-4,3) and ry((6,-2))==(-6,-2)
d=lambda a,b:((a[0]-b[0])**2+(a[1]-b[1])**2)**.5
S=lambda V:list(zip(V,V[1:]+V[:1])); per=lambda V:sum(d(a,b) for a,b in S(V)); area=lambda V:abs(F(sum(a[0]*b[1]-a[1]*b[0] for a,b in S(V)),2))
R=[(-3,2),(4,2),(4,-2),(-3,-2)]
assert d((-3,4),(5,4))==8 and per(R)==22 and area(R)==28 and area([(-2,-1),(2,-1),(2,4)])==10 and d((0,0),(0,-4))==4 and d((2,-3),(2,5))==8
f=lambda a,b,c:(a[0]+c[0]-b[0],a[1]+c[1]-b[1])   # 4th vertex of a rectangle
assert f((-2,1),(4,1),(4,-2))==(-2,-2) and f((-1,4),(5,4),(5,-1))==(-1,-1) and per([(-1,4),(5,4),(5,-1),(-1,-1)])==22
sq=[(-4,2),(1,2),(1,-3),(-4,-3)]; assert area(sq)==25 and len({d(a,b) for a,b in S(sq)})==1 and area([(0,0),(4,0),(0,3)])==6
assert 3*2-1==5 and -3*2+1==-5 and -3*-1+1!=2 and 2*1+1==3 and 0-4==-4 and -3+5!=1
# read from pictures: P(2,4) Q(-3,1) R(5,-5); J(3,5) K(-5,2) L(-2,-4) M(0,-6) match the plotted coordinates. a=-5: |a|=5, a<0
