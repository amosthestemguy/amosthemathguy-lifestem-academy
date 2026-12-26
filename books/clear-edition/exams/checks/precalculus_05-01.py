# Answers of exams/precalculus/05-01.tex, computed from the problems. Idea answers (words, pictures, reading) were solved again by hand.
from pc import *
def sy(E,A):
    r=solve(E,[x,y],dict=True);r={(simplify(d[x]),simplify(d[y])) for d in r if im(d[x])==0 and im(d[y])==0};assert r==set(A),(r,A)
sy([y-x**2+3,y-x-3],[(3,6),(-2,1)]);sy([y-x**2-4*x,2*x-y-1],[(-1,-3)]);assert discriminant(x**2-x+3,x)==-11;sy([x**2+y**2-25,y-x+1],[(4,3),(-3,-4)]);sy([x**2+y**2-10,x+y-4],[(1,3),(3,1)]);sy([x**2+y**2-13,x**2-y**2-5],[(p,q) for p in(3,-3) for q in(2,-2)]);sy([x**2+y**2-20,y-x**2],[(2,4),(-2,4)]);sy([x*y-12,y-x-1],[(3,4),(-4,-3)]);sy([x+y-14,x**2+y**2-106],[(5,9),(9,5)]);sy([x**2+y**2-100,y-x-2],[(-8,-6),(6,8)])
sy([y-x**2,y-2*x-3],[(3,9),(-1,1)]);sy([y-x**2+4,y+3*x],[(1,-3),(-4,12)]);sy([y-x**2+2*x,y-2*x+4],[(2,0)]);sy([x**2+y**2-5,y-2*x],[(1,2),(-1,-2)]);sy([x**2+y**2-17,x+y-5],[(1,4),(4,1)]);sy([x*y-10,y-x+3],[(5,2),(-2,-5)]);sy([x**2+y**2-25,x**2-y**2-7],[(p,q) for p in(4,-4) for q in(3,-3)]);sy([2*x**2+y**2-17,x**2+y**2-13],[(p,q) for p in(2,-2) for q in(3,-3)]);sy([y-x**2-1,y-9+x**2],[(2,5),(-2,5)]);assert solve(sqrt(x)-x+2)==[4];assert 4**(2-1)==2**2 and 3**2==9;assert 8-5==3 and 40==5*8;assert 5+12==17 and 25+144==169
sy([y-x**2,y+x**2-8],[(2,4),(-2,4)]);sy([y-5,x**2+y**2-25],[(0,5)]);assert discriminant(x**2-x-k,x).subs(k,R(-1,4))==0;assert 2*4*4==32
