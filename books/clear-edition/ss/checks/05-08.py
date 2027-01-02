from _c567 import *
# Pictures (regions of Examples 9 to 12): corner points and shaded sides re-solved by hand.
r=symbols('r',real=True)
def S(*rel):
    o=S_all
    for q in rel: o=o&solve_univariate_inequality(q,r,relational=False)
    return o
S_all=Interval(-oo,oo)
def show(I,v='x'):
    if isinstance(I,Union): return [show(i,v) for i in sorted(I.args,key=lambda i:i.start)]
    lo,hi=I.start,I.end; L='<' if I.left_open else r'\le'; R='<' if I.right_open else r'\le'
    if lo==-oo: return v+R+f(hi)
    if hi==oo: return v+('>' if I.left_open else r'\ge')+f(lo)
    return f(lo)+L+v+R+f(hi)
_n=norm
E(1,show(S(1<2*r+3,2*r+3<=11)));E(2,show(S(-5<=3-2*r,3-2*r<7)));E(3,show(S(2*r+1>5,r-3<=4)));E(4,show(S(r**2-r-6<0)));E(5,*show(S(r**2-5*r+4>0)));E(6,*show(S(2*r**2+r-3>=0)));E(7,show(S(3*r**2<12*r)));E(8,*show(S(r**2-36>0),'k'))
assert 0+2*0<=6 and 0>-1;E(9,'(0,0)');E(10,'broken');E(11,*[(2,j) for j in range(9) if j>=1 and j>=2 and 2+j<=6]);assert 2*0+3*4==12==2*6;E(12,r'2x+3y\le12')
W(show(S(r*(12-r)>=32)))
Q=lambda i,*z:P(i,*z)
Q(1,show(S(3<2*r+1,2*r+1<=9)));Q(2,show(S(-4<3*r+2,3*r+2<14)));Q(3,show(S(-4<5-3*r,5-3*r<=8)));Q(4,show(S(3*r-2>1,r+4<=9)));Q(5,show(S(r**2-9<0)));Q(6,*show(S(r**2-7*r+10>0)));Q(7,show(S(r**2+2*r-15<=0)));Q(8,*show(S(2*r**2-5*r+2>=0)));Q(9,*show(S(2*r**2>10*r)))
Q(10,','.join(str(i) for i in range(20) if i*i-2*i-8<0));Q(11,show(S(r**2-64<0),'k'));Q(12,*[p for p in [(1,1),(3,4),(5,0)] if p[1]<p[0]+2 and sum(p)<=6]);assert not(4<3+2 and 7<=6);Q(13,r'y\le2x-1');assert not 3*2-2>5;Q(14,'No','broken');Q(15,*[(i,1) for i in range(1,9) if i+1<=4])
Q(16,show(S(6-r-r**2>0)));I=S(-3<=1-2*r,1-2*r<9);Q(17,show(I),','.join(str(i) for i in range(-9,9) if i in I));assert 2*5+0==10==0+10;Q(18,r'2x+y\le10')
done()
