from _c0104 import *
t=T('03-02'); P,E=t.P,t.E; x=symbols('x')
def reg(a,b,c,ab,ac,bc,abc): return [a-ab-ac+abc,b-ab-bc+abc,c-ac-bc+abc,ab-abc,ac-abc,bc-abc,abc]
def pic(q): return [z.strip() for z in q]
v=reg(30,26,24,12,10,9,5);E(1,*v,60-sum(v));assert v==[13,10,10,7,5,4,5]
E(2,sum(v[:3]));E(3,sum(v[3:6]),sum(v[3:]));E(4,v[0]+v[4])
E(5,v[1]+v[2]+v[5]);U=set(range(1,13));A={n for n in U if n%2==0};B={n for n in U if n%3==0};C={n for n in U if 12%n==0}
assert (A&B&C,(A&C)-B,(B&C)-A,(A&B)-C,U-A-B-C,A-B-C,B-A-C,C-A-B)==({6,12},{2,4},{3},set(),{5,7,11},{8,10},{9},{1});t.hand([6])
un=lambda *z:sum(reg(*z))
E(7,un(22,18,15,8,6,5,3));f=lambda a,b,c,p,q,r,n:(lambda s:(s,min(reg(a,b,c,p,q,r,s))>=0))(solve(a+b+c-p-q-r+x-n)[0])
def tri(*z): s,ok=f(*z);assert ok,z;return s
E(8,tri(20,18,16,8,7,5,37));E(9,tri(48,45,40,18,15,14,95));E(10,50-(12+9+8+6+5+3));E(11,tri(40,35,30,15,12,10,73),13+x,10+x,8+x);assert expand(sum(reg(40,35,30,15,12,10,x)))==68+x
E(12,solve(30+7*x-65)[0],30);t.W(100-un(27,23,90,4,24,20,3));assert min(reg(27,23,90,4,24,20,3))>=0
v=reg(34,30,28,13,11,9,4);assert min(v)>=0
for n,w in enumerate((v[3],v[0],v[1],sum(v[3:6]),sum(v),70-sum(v),v[2]+v[5]),1): P(n,w)
P(8,un(25,20,17,9,8,6,4));P(9,tri(19,16,14,7,5,6,34));U=set(range(1,11));A={1,3,5,7,9};B={2,3,5,7};C={5,10};P(10,r'\{5\}',r'\{4,6,8\}');assert A&B&C=={5} and U-A-B-C=={4,6,8}
P(11,48-42);s=tri(32,30,27,13,12,11,60);P(12,s);v=reg(32,30,27,13,12,11,s);P(13,v[0]);P(14,sum(v[:3]));P(15,tri(55,50,45,20,18,15,106));P(16,solve(66+6*x-90)[0]);t.done()
