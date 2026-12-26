from sympy import symbols,solve
x=symbols('x'); q=lambda a,b:solve(a-b,x)[0]
assert q(4*x-3,2*x+9)==6 and 4*6-3==21 and 180-35-65==80 and q(5*x+1,3*x+15)==7 and q(3*x+4,6*x-20)==8 and 180-50-70==60
# Ex 4: AB=9 sin65/sin40 but DE=9 sin65/sin75, so the triangles differ.
# By hand: tests Ex 1-4, 6, Pr 1-6, 10; proofs Ex 8-10, Pr 11, 12.
# Added examples (numbers above are from before they were added):
assert q(5*x-4,3*x+10)==7 and 5*7-4==31==3*7+10
