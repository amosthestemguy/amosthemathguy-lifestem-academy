from sympy import *
x,y,w=symbols('x y w'); s=lambda e,v=x:solve(e,v)[0]
assert 180-68==112
v=s(5*x+30-180); assert (v,2*v+10,3*v+20)==(30,70,110)
v=s(4*x-15-2*x-35); assert (v,4*v-15)==(25,85)
v=s(3*x+4-5*x+10); assert (v,3*v+4)==(7,25)
v,u=s(3*x-4-x-10),s(2*y+1-y-7,y); assert (v,u,3*v-4,2*u+1)==(7,6,17,13)
assert s(2*(14+w)-46,w)==9 and 2*7==14
v=s(3*x-4-x-10); assert 3*v-4+v+10==34 and s(4*y-1-15,y)==4
M=Matrix; f=lambda A,B,C:tuple(M(A)+M(C)-M(B)); mid=lambda A,C:tuple((M(A)+M(C))/2)
assert f((-2,1),(3,1),(5,4))==(0,4) and mid((1,1),(7,5))==(4,3)==mid((6,1),(2,5))
al=lambda A,B,C:{f(A,B,C),f(B,A,C),f(A,C,B)}
assert al((1,2),(5,3),(7,7))=={(3,6),(11,8),(-1,-2)}
# practice (1, 2: opposite equal, consecutive 180-65, 180-55)
v=s(5*x+5-180); assert (v,3*v+10,2*v-5)==(35,115,65)
v=s(5*x-8-3*x-34); assert (v,5*v-8)==(21,97)
v=s(4*x+1-6*x+9); assert (v,4*v+1)==(5,21)
v=s(2*x+3-4*x+15); assert 2*v+3==21
assert 52/2-16==10 and 22/2==11
v=s(2*y+1-3*y+4,y); assert (v,2*(2*v+1))==(5,22)
v=s(3*x+24+x-180); assert (180-v,v)==(141,39)
assert f((-2,1),(4,1),(6,5))==(0,5) and mid((-3,-2),(5,4))==(1,1) and al((0,0),(4,0),(1,3))=={(5,3),(-3,3),(3,-3)}
# Added examples (numbers above are from before they were added):
v=s(w+2*w+3-18,w); assert (v,2*v+3,2*(v+2*v+3))==(5,13,36)
v=s(x+9-2*x-2); assert (v,2*(v+9),2*(2*v+2))==(7,32,32)
