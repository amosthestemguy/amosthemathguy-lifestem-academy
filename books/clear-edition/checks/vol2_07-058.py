from tex_v2c78 import *
equation_topic('07-058',skip=lambda a:'student' in a or 'tank' in a)
# added examples
x=S.Symbol('x')
assert S.solve(S.Rational(1,3)+S.Rational(1,6)-1/x,x)==[2] and S.solve(3/(x-3)+2/(x+3)-13/(x**2-9),x)==[2]
assert set(S.solve(x/(x+2)+1/(x-4)-20/((x+2)*(x-4)),x))=={6,-3}
assert S.solve(x-1-3*(x-1),x)==[1] and S.solve(x/(x-1)-1/(x-1)-3,x)==[]
