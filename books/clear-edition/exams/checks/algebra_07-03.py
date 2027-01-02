from _alg import *
def S(*e):return {(u[x],u[y]) for u in solve(e,[x,y],dict=True) if u[x].is_real and u[y].is_real}
def C(s,*e):
    assert S(*e)==set(s),(S(*e),s);return True
C([(3,7),(-2,2)],y-x**2+2,y-x-4);C([(-2,5),(1,2)],y-x**2-1,x+y-3);C([(3,2)],y-x**2+4*x-5,y-2*x+4);C([],y-x**2-3,y-x);C([(-4,-3),(3,4)],x**2+y**2-25,y-x-1);C([(3,1),(-3,-1)],x**2+y**2-10,x-3*y)
C([(3,2),(3,-2),(-3,2),(-3,-2)],x**2+y**2-13,x**2-y**2-5);C([(2,4),(-2,4)],x**2+y**2-20,y-x**2);C([(1,4),(-1,-4)],x**2+y**2-17,y-4*x);C([(-6,-2),(2,6)],x*y-12,y-x-4);C([(4,7),(7,4)],x+y-11,x**2+y**2-65);C([(-8,-6),(6,8)],x**2+y**2-100,y-x-2)
assert discriminant(x**2-6*x+4+5,x)==0
cs=lambda u,v:'$\\begin{cases}'+u+'\\\\ '+v+'\\end{cases}$'
def Q(u,v,s,*e):P('Solve: '+cs(u,v),s,S(*e))
Q('y=x^2','y=x+6','$(3,9)$ and $(-2,4)$',y-x**2,y-x-6)
Q('y=x^2-3','y=2x','$(3,6)$ and $(-1,-2)$',y-x**2+3,y-2*x)
Q('y=x^2+2x','x+y=4','$(1,3)$ and $(-4,8)$',y-x**2-2*x,x+y-4)
P('Solve: '+cs('y=x^2+4','y=4x'),'$(2,8)$',C([(2,8)],y-x**2-4,y-4*x))
Q('x^2+y^2=25','y=3','$(4,3)$ and $(-4,3)$',x**2+y**2-25,y-3)
Q('x^2+y^2=5','y=2x','$(1,2)$ and $(-1,-2)$',x**2+y**2-5,y-2*x)
Q('x^2+y^2=25','x+y=7','$(3,4)$ and $(4,3)$',x**2+y**2-25,x+y-7)
P('Solve: '+cs('x^2+y^2=10','x^2-y^2=8'),r'$(3,1)$, $(3,-1)$, $(-3,1)$, $(-3,-1)$',C([(3,1),(3,-1),(-3,1),(-3,-1)],x**2+y**2-10,x**2-y**2-8))
P('Solve: '+cs('2x^2+y^2=17','x^2+y^2=13'),r'$(2,3)$, $(2,-3)$, $(-2,3)$, $(-2,-3)$',C([(2,3),(2,-3),(-2,3),(-2,-3)],2*x**2+y**2-17,x**2+y**2-13))
Q('xy=10','y=x-3','$(5,2)$ and $(-2,-5)$',x*y-10,y-x+3)
Q('x^2+y^2=12','y=x^2',r'$(\sqrt3,3)$ and $(-\sqrt3,3)$',x**2+y**2-12,y-x**2)
P('Two numbers differ by 3. Their product is 40. Find the two positive numbers.','5 and 8',8-5==3 and 8*5==40)
P('A rectangle has perimeter 34 cm and diagonal 13 cm. Find its sides.','5 cm and 12 cm',C([(5,12),(12,5)],x+y-17,x**2+y**2-169))
P('For what values of $k$ does the line $y=k$ meet the circle $x^2+y^2=9$ exactly once?',r'$k=3$ or $k=-3$',{3,-3})
nr=lambda *e:len(S(*e))
M('How many real solutions? '+cs('y=x^2-1','y=x-3'),'0',['1','2','3'],nr(y-x**2+1,y-x+3))
M('How many points do the graphs of $x^2+y^2=4$ and $y=x^2-2$ share?','3',['1','2','4'],nr(x**2+y**2-4,y-x**2+2))
M('Which point is a solution? '+cs('y=x^2-5','x^2+y^2=25'),'$(3,4)$',['$(4,3)$','$(3,-4)$','$(5,0)$'],lambda s:(lambda q:q[1]==q[0]**2-5 and q[0]**2+q[1]**2==25)(val(s)))
M('If $x+y=6$ and $x^2-y^2=24$, find $x-y$.','4',['18','30','2'],24//6,r'$x^2-y^2=(x+y)(x-y)$')
M('If $x+y=5$ and $xy=3$, find $x^2+y^2$.','19',['25','22','16'],25-6,r'$(x+y)^2-2xy$')
M('The line $y=2x+c$ touches $y=x^2$ at exactly one point. Find $c$.','$-1$',['0','1','2'],solve(discriminant(x**2-2*x-c,x),c)[0])
M('One solution of '+cs('y=x^2-x','y=3x+5')+' is $(5,20)$. What is the other?','$(-1,2)$',['$(1,8)$','$(-5,-10)$','$(-1,-2)$'],lambda s:val(s) in S(y-x**2+x,y-3*x-5))
M('What is the greatest number of points where a line can meet a parabola?','2',['1','3','4'],'hand','the equation has degree 2')
finish('exams/algebra/07-03.tex',17)
