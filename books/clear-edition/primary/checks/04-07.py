from _c14 import *
t=T('04-07');E,P=t.E,t.P
# pictures: 3x3 square, cubes of side 3, 2, 4, 5 (by code), squares 1-5, bars 2..32, tree 72=(2(2x2))(3x3), 6x6 square
E(1,4**2);E(2,*[n*n for n in range(1,7)]);E(3,13**2);E(4,2**3);E(5,4**3);E(6,*[2**k for k in range(1,6)]);E(7,3**4);E(8,10**3,10**6);E(9,5**2+2**3);assert 2**3*3**2==72;E(10,'2^3\\times 3^2',72);E(11,2**7);t.W(3**2,3**3,3**4)
P(1,'6^2',6**2);P(2,'5^3',5**3)
for i,v in enumerate((9**2,15**2,6**3,2**6,5**4,10**5),3):P(i,v)
assert 2**5>5**2;P(9,2**5,5**2);P(10,4**2+3**3);P(11,10**2-2**4);assert 2**3*5**2==200;P(12,'2^3\\times 5^2')
S=[(a*a,b*b) for a in range(1,10) for b in range(a,10) if a*a+b*b==100];assert S==[(36,64)];P(13,'36 and 64');S=[n for n in range(2,100) if any(k*k==n for k in range(10)) and any(k**3==n for k in range(6))];assert S==[64];P(14,64);t.done()
