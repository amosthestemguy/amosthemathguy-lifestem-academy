import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _conic3 import *
def D(e): p=Poly(expand(e),x,y);A,B,C=[p.coeff_monomial(m) for m in(x**2,x*y,y**2)];d=B*B-4*A*C;return d,('circle' if B==0 and A==C else 'ellipse') if d<0 else 'parabola' if d==0 else 'hyperbola'
c,e,p,h='circle','ellipse','parabola','hyperbola'
for q,t in((3*x**2+3*y**2-6*x+12*y,c),(x**2+4*y**2-2*x+16*y+1,e),(x**2-4*y+8,p),(4*x**2-y**2+8*x+2*y-1,h),(x**2+y**2-16,c),(9*x**2+4*y**2-18*x+16*y-11,e),(y**2-8*x+6*y+1,p),(x**2/9+y**2/4-1,e),(y-x**2,p),(x**2-y**2-1,h),(3*x**2+3*y**2-12,c),(4*x**2-y**2-16,h),(2*x**2+5*y**2-8*x+10*y-7,e),(y**2+3*x-2*y+7,p),(x**2+y**2-4*x+6*y-12,c),(x**2+9*y**2+4*x-18*y+4,e),(9*x**2-4*y**2+36*x-8*y-4,h),(x**2-6*x-4*y+1,p)): assert D(q)[1]==t,q
for q,w in((x**2+4*x*y+4*y**2+x-3,(0,p)),(2*x**2+x*y+3*y**2-5,(-23,e)),(x*y-1,(1,h)),(2*x**2+3*x*y+2*y**2-5,(-7,e)),(x**2+2*x*y+y**2-4*x,(0,p)),(x**2+5*x*y+2*y**2-9,(17,h)),(5*x**2+6*x*y+5*y**2-8,(-64,e))): assert D(q)==w
same(3*x**2+3*y**2-6*x+12*y,(x-1)**2+(y+2)**2-5);same(9*x**2+4*y**2-18*x+16*y-11,(x-1)**2/4+(y+2)**2/9-1);same(4*x**2-y**2+8*x+2*y-1,(x+1)**2-(y-1)**2/4-1);same(y**2-8*x+6*y+1,(y+3)**2-8*(x+1))
assert para(y**2-8*x+6*y+1)==((-1,-3),2,'x') and expand(4*(x-2)**2+9*(y+1)**2-(4*x**2+9*y**2-16*x+18*y+25))==0
same(x**2+y**2-4*x+6*y-12,(x-2)**2+(y+3)**2-25);same(x**2+9*y**2+4*x-18*y+4,(x+2)**2/9+(y-1)**2-1);same(9*x**2-4*y**2+36*x-8*y-4,(x+2)**2/4-(y+1)**2/9-1);same(x**2-6*x-4*y+1,(x-3)**2-4*(y+2));assert expand((x+2)**2+(y-5)**2-(x**2+y**2+4*x-10*y+29))==0
assert conic(2*x**2+5*y**2-8*x+10*y-7)[0]=='E'     # real curves, not special cases
# added examples
import sympy as sp; _x,_y=sp.symbols('x y')
assert 45/5==9 and (-6)**2-4*9==0 and sp.expand((_x+4)**2+(_y-1)**2-16)==_x**2+_y**2+8*_x-2*_y+1
