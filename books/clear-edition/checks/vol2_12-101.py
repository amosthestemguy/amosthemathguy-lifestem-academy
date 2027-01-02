from math import comb as C
from sympy import symbols,expand,Poly
x,y,a=symbols('x y a')
q=lambda p,k,v=x:Poly(expand(p),v).coeff_monomial(v**k)
e=lambda p,r:expand(p-r)==0
assert [C(5,2),C(8,3),C(7,4),C(4,0),C(4,4)]==[10,56,35,1,1] and [[C(n,k) for k in range(n+1)] for n in(5,6)]==[[1,5,10,10,5,1],[1,6,15,20,15,6,1]]
assert e((x+y)**3,x**3+3*x**2*y+3*x*y**2+y**3) and e((x+2)**4,x**4+8*x**3+24*x**2+32*x+16) and e((x+1)**5,x**5+5*x**4+10*x**3+10*x**2+5*x+1) and e((x-3)**3,x**3-9*x**2+27*x-27) and e((2*a-3)**3,8*a**3-36*a**2+54*a-27)
assert q((2*x-3)**5,3)==720 and q((x+3)**8,5)==1512 and q((2*x-1)**6,2)==60 and q((x+2)**7,4)==280 and q((x**2+2)**4,4)==24 # times x^4
assert [C(6,3),C(9,2),C(10,7)]==[20,36,120] and [C(7,k) for k in range(8)]==[1,7,21,35,35,21,7,1]
assert e((x+y)**4,x**4+4*x**3*y+6*x**2*y**2+4*x*y**3+y**4) and e((x+3)**3,x**3+9*x**2+27*x+27) and e((x-1)**4,x**4-4*x**3+6*x**2-4*x+1) and e((x-2)**5,x**5-10*x**4+40*x**3-80*x**2+80*x-32) and e((3*x+1)**3,27*x**3+27*x**2+9*x+1) and e((2*x-y)**4,16*x**4-32*x**3*y+24*x**2*y**2-8*x*y**3+y**4)
assert q((x+2)**6,4)==60 and q((3*x-2)**5,3)==1080 and q((x-4)**6,4)==240 and q((x+1)**10,7)==120 and q((x**2+3)**4,4)==54
# added examples
assert C(11,9)==C(11,2)==55 and e((x+4)**3,x**3+12*x**2+48*x+64) and e((x-3*y)**4,x**4-12*x**3*y+54*x**2*y**2-108*x*y**3+81*y**4) and q((x-1)**8,4)==70
