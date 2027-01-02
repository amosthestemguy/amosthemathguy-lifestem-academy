from _c0104 import *
t=T('02-04'); P,E=t.P,t.E; r=sqrt; e=lambda z:radsimp(expand(z))
t.hand([1])  # sets: 6 in N, 0 in W, -4 in Z, 3/5 in Q, sqrt 7 irrational
assert r(7).is_irrational
for n,v in((2,r(98)),(3,3*r(20)),(4,4*r(3)),(5,r(8)+r(50)),(6,r(75)-r(12)+r(48)),(8,r(6)*r(10)),(9,e((2+r(3))*(1+r(3)))),(10,e((r(5)+r(2))**2)),(11,e((r(7)+2)*(r(7)-2))),(12,12/r(6)),(13,e(1/(r(3)-1))),(14,e((3+r(2))/(3-r(2))))): E(n,v)
assert r'\sqrt{48}' in t.ex[3][1] and '7\\sqrt2' in t.ex[4][1] and '2\\sqrt{15}' in t.ex[7][1]
E(7,2+4+r(2**2+4**2));assert abs(N(21*r(2))-29.7)<.05;t.W(21*r(2),Rational('29.7'))
assert r(10).is_irrational and pi.is_irrational and r(25)==5;P(1,r(10),r'$\pi$')
for n,v in((2,r(45)),(3,r(128)),(4,2*r(27)),(5,5*r(2)),(6,r(18)+r(32)),(7,r(80)-r(20)),(8,2*r(2)-3*r(18)+r(98)),(9,r(3)*r(12)),(10,r(10)*r(15)),(11,(3*r(5))**2),(12,e((3+r(2))*(1+r(2)))),(13,e((4-r(3))*(4+r(3)))),(14,e((r(6)-r(2))**2)),(15,15/r(5)),(16,r(2)/r(3)),(17,e(2/(3+r(5)))),(18,e(1/(2-r(3)))),(19,e((r(48)+r(27))/r(3))),(20,4*r(72))): P(n,v)
t.done()
