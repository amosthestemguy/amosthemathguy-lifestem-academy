from sympy import *
R=Rational;x=symbols('x');m=lambda a,b,c:R(b)*c/a;S=lambda e:solve(e,x)
def sp(t,a,b):return R(t*a,a+b),R(t*b,a+b)
assert m(8,12,10)==15 and m(3,6,4)==8 and S(x/(x+2)-R(6,9))==[4] and R(5,15)==R(4,12) and R(6,8)!=R(9,10)
assert m(6,9,8)==12 and m(4,6,6)==9 and m(60,90,80)==120 and m(6,9,4)==6 and sp(16,9,15)==(6,10) and sp(18,10,14)==(R(15,2),R(21,2))
# Example 12 is a proof, checked by hand
# practice
assert m(4,10,6)==15 and m(9,6,12)==8 and m(6,8,9)==12 and S(x/(x+3)-R(4,6))==[6] and R(7,14)==R(5,10) and R(4,6)!=R(5,8)
assert m(8,12,10)==15 and m(5,20,2)==8 and m(10,15,6)==9 and m(9,12,6)==8 and sp(20,14,21)==(8,12) and sp(15,8,12)==(6,9) and m(120,150,80)==100
# every triangle used exists
assert all(2*max(t)<sum(t) for t in[(6,9,10),(9,15,16),(10,14,18),(14,21,20),(8,12,15),(10,15,15),(9,12,14)])
# Added examples (numbers above are from before they were added):
assert sp(15,3,2)==(9,6) and R(6,4)==R(9,6) and m(4,8,5)==10 and sp(24,3,5)==(9,15)
