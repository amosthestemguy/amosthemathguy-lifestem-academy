# Examples 1-9 and practice 1-10, 14 are facts about the definitions: checked by hand.
from sympy import *
def name(*p):
    p=[Matrix(q) for q in p]; e=[p[(i+1)%4]-p[i] for i in range(4)]; L=[v.norm() for v in e]
    z=lambda u,v:u[0]*v[1]-u[1]*v[0]==0
    a,b=z(e[0],e[2]),z(e[1],e[3])
    if a and b:
        r=e[0].dot(e[1])==0; h=L[0]==L[1]
        return 'square' if r and h else 'rectangle' if r else 'rhombus' if h else 'parallelogram'
    if a or b: return 'isosceles trapezoid' if (L[1]==L[3] if a else L[0]==L[2]) else 'trapezoid'
    return 'kite' if (L[0]==L[1] and L[2]==L[3]) or (L[1]==L[2] and L[3]==L[0]) else 'other'
assert [name((1,1),(5,1),(6,4),(2,4)),name((0,0),(7,0),(5,4),(2,4)),name((3,0),(5,4),(3,6),(1,4)),name((0,6),(-4,0),(0,-6),(9,0))]==['parallelogram','isosceles trapezoid','kite','kite']
assert [name((0,0),(4,0),(4,4),(0,4)),name((0,0),(6,0),(4,3),(1,3)),name((0,0),(5,0),(8,4),(3,4))]==['square','trapezoid','rhombus']
# Added examples (numbers above are from before they were added):
assert name((0,1),(2,0),(4,4),(2,5))=='rectangle' and name((0,0),(7,0),(5,4),(2,4))=='isosceles trapezoid'
