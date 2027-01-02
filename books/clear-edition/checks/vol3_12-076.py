from sympy import *
x=symbols('x')
def ang(AB,BC,AC,n='ABC'):o={n[2]:AB,n[0]:BC,n[1]:AC};return ''.join(sorted(o,key=o.get))   # vertices, small to large
def sides(A,B,C):assert A+B+C==180;o={'BC':A,'AC':B,'AB':C};return sorted(o,key=o.get)
tri=lambda *s:2*max(s)<sum(s)
rng=lambda a,b:(abs(a-b),a+b)
iv=lambda *q:Intersection(*[i.as_set() for i in q])
assert ang(7,10,15)=='CAB' and ang(12,9,15)=='ACB' and sides(40,75,65)==['BC','AB','AC'] and sides(50,60,70)[-1]=='AB'
assert tri(5,9,13) and not tri(4,9,13) and not tri(3,4,8)
assert rng(8,13)==(5,21) and rng(5,9)==(4,14) and [i for i in range(1,30) if tri(10,4,i)]==list(range(7,14))
assert iv(2*x-x<12,3*x>12)==Interval.open(4,12)
# practice
assert ang(8,6,11)=='ACB' and ang(8,11,6,'DEF')=='EFD' and sides(35,95,50)==['BC','AB','AC'] and ang(15,9,12,'PQR')[-1]=='R' and sides(48,70,62)[0]=='BC'
assert tri(6,8,13) and not tri(5,7,13) and not tri(7,7,14)
assert rng(7,11)==(4,18) and rng(9,14)==(5,23) and rng(6,6)==(0,12) and [i for i in range(1,30) if tri(3,9,i)]==[7,8,9,10,11]
assert iv(2*x<20,4*x>20)==Interval.open(5,10)
v=solve(2*x+3*x-10+x+40-180,x)[0];assert (v,2*v,3*v-10,v+40)==(25,50,65,65)
# Example 12 is a proof, checked by hand
# Added examples (numbers above are from before they were added):
assert tri(6,6,11) and not tri(4,7,12) and rng(5,3)==(2,8)
