from tex_v2c78 import *
equation_topic('07-057',skip=lambda a:'student' in a or 'gallons' in a)
# added examples
x=S.Symbol('x')
assert S.solve((3*x-2)/4-(x+4)/2,x)==[10] and S.solve(S.Rational(3,96)-x/160,x)==[5]
assert set(S.solve((x-3)/2-10/(x-2),x))=={7,-2} and set(S.solve(x/5-20/x,x))=={10,-10}
