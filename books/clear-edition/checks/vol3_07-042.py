import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _conic3 import *
def P(e,v,foc,dr):                         # vertex, focus, directrix value; focus-directrix definition checked too
    (h,k),p,d=para(e);assert (h,k)==v and ((h,k+p) if d=='y' else(h+p,k))==foc and (k-p if d=='y' else h-p)==dr,(e,para(e))
    same((x-foc[0])**2+(y-foc[1])**2-((y if d=='y' else x)-dr)**2,e)
F=R
P(y**2-12*x,(0,0),(3,0),-3);P(x**2+12*y,(0,0),(0,-3),3);P((y+1)**2-4*(x-3),(3,-1),(4,-1),2);P(x**2+8*y,(0,0),(0,-2),2);P(x**2-20*y,(0,0),(0,5),-5);P((y-1)**2-12*(x-2),(2,1),(5,1),-1)
P(x**2-4*x-8*y+28,(2,3),(2,5),1);same(x**2-4*x-8*y+28,(x-2)**2-8*(y-3));P(y**2-6*y-4*x+13,(1,3),(2,3),0);same(y**2-6*y-4*x+13,(y-3)**2-4*(x-1));P(x**2-6*x+11-y,(3,2),(3,F(9,4)),F(7,4))
P(y**2-8*x,(0,0),(2,0),-2);P(x**2-4*y,(0,0),(0,1),-1);P(y**2+16*x,(0,0),(-4,0),4);P(x**2-6*y,(0,0),(0,F(3,2)),-F(3,2));P((y-1)**2-4*(x+2),(-2,1),(-1,1),-3);P((x-5)**2+8*(y-2),(5,2),(5,0),4)
P(y**2+8*x,(0,0),(-2,0),2);P((x-1)**2-8*(y-4),(1,4),(1,6),2)
P(x**2+2*x-4*y+9,(-1,2),(-1,3),1);same(x**2+2*x-4*y+9,(x+1)**2-4*(y-2));same(y**2+4*y-6*x+16,(y+2)**2-6*(x-2));assert para(y**2+4*y-6*x+16)[0]==(2,-2)
P(x**2-10*x+12*y+1,(5,2),(5,-1),5);same(x**2-10*x+12*y+1,(x-5)**2+12*(y-2));P(x**2+4*x+1-y,(-2,-3),(-2,-F(11,4)),-F(13,4))
# added examples
from math import hypot as _h
for _y in(-7,-1.5,2,6):
    assert abs(_h(_y**2/20-5,_y)-abs(_y**2/20+5))<1e-9; _X=(_y+1)**2/8+2; assert abs(_y**2+2*_y-8*_X+17)<1e-9 and abs(_h(_X-4,_y+1)-abs(_X-0))<1e-9
assert abs(_h(3,1-2.25)-(1+2.25))<1e-9
