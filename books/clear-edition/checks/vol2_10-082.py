from sympy import log,simplify,Rational as R,E,floor,S
T=[(2,8,3),(3,81,4),(5,125,3),(7,7,1),(5,1,0),(2,R(1,16),-4),(3,R(1,9),-2),(9,3,R(1,2)),(8,2,R(1,3)),(10,1000,3),(10,R(1,100),-2),(E,E**2,2),(E,1,0),
(2,32,5),(4,64,3),(6,36,2),(9,9,1),(12,1,0),(2,R(1,8),-3),(5,R(1,25),-2),(49,7,R(1,2)),(27,3,R(1,3)),(10,10**5,5),(10,R(1,1000),-3),(E,E**5,5),(E,1/E,-1),(2,256,8)]
for b,x,y in T: assert abs((log(x)/log(b)-y).evalf())<1e-12 and simplify(S(b)**y-x)==0,(b,x)
assert floor(log(100)/log(2))==6 and floor(log(50)/log(3))==3
# added examples
for b,x,y in [(2,16,4),(16,8,R(3,4)),(E,E**R(1,2),R(1,2))]: assert abs((log(x)/log(b)-y).evalf())<1e-12
assert floor(log(200)/log(5))==3
