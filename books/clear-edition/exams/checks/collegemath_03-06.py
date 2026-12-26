from _cm import *
X=[-3,-2,-1.5,.5,1,2.5,4];mx=lambda p:(p[0],-p[1]);my=lambda p:(-p[0],p[1]);mo=lambda p:(-p[0],-p[1])
def sym(f):
    y=all(abs(f(-x)-f(x))<1e-9 for x in X);o=all(abs(f(-x)+f(x))<1e-9 for x in X)
    return 'y-axis' if y else 'origin' if o else 'neither'
same=lambda f,g:all(abs(f(x)-g(x))<1e-9 for x in X)
A=(3,2);E(1,mx(A),my(A),mo(A));E(2,my((-5,4)));E(3,(0,7));E(4,(6,2));E(5,'y=-sqrt x','y=sqrt -x')
f=lambda x:2*x+3;assert same(lambda x:-f(x),lambda x:-2*x-3) and same(lambda x:f(-x),lambda x:-2*x+3);E(6,'y=-2x-3');E(7,'-2x+3')
E(8,sym(lambda x:x*x-2));E(9,sym(lambda x:x**3));E(10,sym(lambda x:x*x+x));E(11,'y-axis');E(12,mo((4,-3)));assert all(abs(3+d-3)==abs(3-d-3) for d in X);E(13,'x=3');W(*map(my,[(1,0),(6,5),(4,-3)]))
P(1,mx((4,-9)));P(2,my((-3,-8)));P(3,mo((6,-1)));P(4,(-2,7));P(5,'y=-x^2-1');assert same(lambda x:4*(-x)-5,lambda x:-4*x-5);P(6,'y=-4x-5');P(7,sym(lambda x:x**4+3));P(8,sym(lambda x:5*x));P(9,sym(lambda x:2*x+1));P(10,sym(lambda x:1/x));P(11,'x=-4');P(12,12)
yes(13,[sym(g) for g in(lambda x:x*x-6,lambda x:x-6,lambda x:x**3,lambda x:(x-6)**2)]==['y-axis','neither','origin','neither'],'x^2-6');yes(14,[sym(g) for g in(lambda x:x**3-x,lambda x:x*x,abs,lambda x:x**3+1)]==['origin','y-axis','y-axis','neither'],'x^3-x')
P(15,mx((2,9)));P(16,my((2,9)));P(17,2);P(18,3);P(19,'sf A' if 0 else 'A');P(20,8);P(21,'y=-sqrt x')
done()
