from _c0104 import *
t=T('02-02'); P,E=t.P,t.E; x=symbols('x'); R=Rational; lg=lambda b,a:simplify(log(a)/log(b)).expand(force=True) if 0 else nsimplify(N(log(a)/log(b),30),rational=True,tolerance=1e-15)
E(1,lg(2,32));E(2,lg(3,R(1,9)));E(3,lg(4,2));E(4,3+1);assert lg(5,125)+lg(5,5)-0==4;E(5,lg(6,36));E(6,lg(2,8));assert lg(6,4*9)==2 and 40/5==8;E(7,lg(5,R(100,4)));E(8,lg(9,27))
a,b,c=symbols('x y z',positive=True);assert simplify(expand_log(log(a*b**2/c))-(log(a)+2*log(b)-log(c)))==0;E(9,r'\dfrac{xy^2}{z}')
E(10,R(str(round(N(log(30)/log(5)),3))));assert abs(N(log(30)/log(10))-1.4771)<5e-5 and abs(N(log(5)/log(10))-.6990)<5e-5;E(11,lg(8,32));E(12,6);assert abs(N(log(25)/log(3)*log(27)/log(5))-6)<1e-12
def S(f,cands,dom):  # algebraic candidates, keep those in the domain that satisfy the printed equation
    return [v for v in cands if all(d.subs(x,v)>0 for d in dom) and abs(N(f.subs(x,v)))<1e-12]
l=lambda b,e:log(e)/log(b)
for n,f,cand,dom in((13,l(2,x-1)-3,solve(x-1-8),[x-1]),(14,l(x,64)-3,[v for v in solve(x**3-64) if v.is_real],[x]),(15,l(3,x)+l(3,x-6)-3,solve(x*(x-6)-27),[x,x-6]),(16,l(10,3*x+4)-l(10,x)-1,solve(3*x+4-10*x),[x]),(17,l(3,x)+l(9,x)-3,[9,-9,3,27],[x])):
    r=S(f,cand,dom);assert len(r)==1;E(n,*r)
t.W(3,5,100)
P(1,lg(3,81));P(2,lg(2,R(1,8)));P(3,lg(9,3));P(4,lg(4,64)-1+0);P(5,lg(10,100));P(6,lg(3,27));P(7,lg(6,9*4));P(8,lg(8,32));P(9,lg(2,R(6**3,27)));P(10,r'\frac{a^3}{bc^2}');P(11,R(str(round(1.6990/.6021,2))));assert abs(N(l(4,50))-2.82)<.005
assert abs(N(l(2,9)*l(3,8))-6)<1e-12;P(12,'=6')
for n,f,cand,dom in((13,l(5,x)-3,[125],[x]),(14,l(3,2*x+1)-2,solve(2*x+1-9),[2*x+1]),(15,l(x,81)-4,[3],[x]),(16,l(2,x)+l(2,x-2)-3,solve(x*(x-2)-8),[x,x-2]),(17,l(10,x+1)+l(10,x-2)-1,solve((x+1)*(x-2)-10),[x+1,x-2]),(18,l(2,5*x+2)-l(2,x-1)-3,solve(5*x+2-8*(x-1)),[x-1,5*x+2]),(20,l(2,x)+l(4,x)-6,[16],[x])):
    r=S(f,cand,dom);assert len(r)==1;P(n,*r)
assert 2**3*3==24;P(19,'$3p+q$');t.done()
