import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _conic3 import *
E=lambda h,k,X,Y:(x-h)**2/Integer(X)+(y-k)**2/Integer(Y)-1
c=lambda h,k,X,Y:conic(E(h,k,X,Y))
assert c(0,0,25,9)==('E',(0,0),25,9,16,'x') and c(0,0,16,49)==('E',(0,0),49,16,33,'y') and c(2,-1,9,25)==('E',(2,-1),25,9,16,'y')
def write(ctr,a,cc,d): b2=a*a-cc*cc;return E(*ctr,*((a*a,b2) if d=='x' else(b2,a*a)))
assert write((0,0),13,12,'y')==E(0,0,25,169) and write((0,0),6,4,'x')==E(0,0,36,20) and write((2,R(-3+5,2)),R(10,2),R(5+3,2),'y')==E(2,1,9,25)
same(4*x**2+9*y**2-16*x+18*y-11,E(2,-1,9,4));same(4*x**2+9*y**2-8*x+36*y+4,E(1,-2,9,4));same(9*x**2+4*y**2-36*x+8*y+4,E(2,-1,4,9))
assert conic(4*x**2+9*y**2-16*x+18*y-11)[4:]==(5,'x') and conic(9*x**2+4*y**2-36*x+8*y+4)[4:]==(5,'y')
assert c(0,0,9,4)[2:]==(9,4,5,'x') and c(0,0,25,16)[2:]==(25,16,9,'x') and c(0,0,36,100)[2:]==(100,36,64,'y') and c(1,-2,4,9)[5]=='y' and c(-3,2,36,11)[4:]==(25,'x')
assert write((0,0),10,6,'x')==E(0,0,100,64) and c(0,0,4,49)[2:4]==(49,4) and write((4,1),5,3,'x')==E(4,1,25,16)
same(x**2+4*y**2-4,E(0,0,4,1));same(16*x**2+25*y**2-400,E(0,0,25,16));same(x**2+4*y**2-2*x+16*y+1,E(1,-2,16,4));same(9*x**2+y**2+18*x-4*y+4,E(-1,2,1,9))
# picture 14: ends (+-4,0),(0,+-2)
# added examples
from math import cos as _c, sin as _s, hypot as _h
for _t in(.2,1.3,2.9,5):
    assert abs(_h(10*_c(_t)-8,6*_s(_t))+_h(10*_c(_t)+8,6*_s(_t))-20)<1e-9 and abs(25*(2*_c(_t))**2+4*(5*_s(_t))**2-100)<1e-9
assert 8**2/64==1==3**2/9
