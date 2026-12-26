from tex_v2c78 import *
simplify_topic('07-053',skip=lambda a:'student' in a)
# added examples
x,a,b=S.symbols('x a b')
assert S.cancel((x**2+6*x+9)/(2*x)*4/(x+3)-2*(x+3)/x)==0 and S.cancel((4-x)/(3*x)*6*x**2/(x**2-16)+2*x/(x+4))==0
assert S.cancel(8*a**2/(5*b)/(4*a/(15*b**2))-6*a*b)==0 and S.cancel(x/4/(8/x)-x**2/32)==0 and S.cancel(x/4/(8/x)-4/x*8/x)!=0
