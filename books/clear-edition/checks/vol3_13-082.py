from sympy import *
R=Rational;x=symbols('x')
def k(p,q):s={R(a,b) for a,b in zip(sorted(p),sorted(q))};return s.pop() if len(s)==1 else None
assert k((6,8,10),(9,12,15))==R(2,3) and k((4,6,8),(6,9,14)) is None and k((12,5,9),(15,36,27))==R(1,3)
assert solve(R(5,15)-9/(3*x),x)==[9] and k((5,7,9),(15,21,27))==R(1,3) and [i*R(30,12) for i in(7,9)]==[R(35,2),R(45,2)]
assert R(4,10)==R(6,15) and R(8,12)==R(12,18)==R(2,3) and solve(R(8,12)-12/x,x)==[18] and R(8,12)==R(12,18) and R(2,3)*21==14
# practice (12 theorem; 13 and Examples 10-11 proofs, checked by hand)
assert k((4,6,8),(6,9,12))==R(2,3) and k((3,5,7),(6,10,15)) is None and k((5,7,9),(27,15,21))==R(1,3) and k((10,15,20),(6,9,12))==R(5,3)
assert k((6,8,10),(9,12,15))**2==R(4,9) and solve(R(4,12)-9/(x+2),x)==[25] and R(6,8)==R(9,12)==R(3,4) and R(5,10)!=R(8,15)
assert R(10,4)*6==15 and [i*R(12,8) for i in(10,14)]==[15,21] and R(6,15)==R(8,20) and R(6,15)*25==10
# Added examples (numbers above are from before they were added):
assert k((9,12,18),(6,8,12))==R(3,2) and R(2,3)==R(8,12) and R(4,8)==R(6,12)
