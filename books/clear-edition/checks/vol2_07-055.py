from tex_v2c78 import *
simplify_topic('07-055',skip=lambda a:'student' in a)
# added examples
x=S.Symbol('x')
assert S.cancel((x**2+2*x-8)/(x+4)-(x-2))==0 and S.cancel((5*x-(x-4))/(x+2)-4*(x+1)/(x+2))==0
assert S.cancel((5*x-(x-4)-(4*x-4))/(x+2))!=0 and S.cancel(3+2/x-(3*x+2)/x)==0 and S.cancel(4/(x-2)-16/(x**2-4)-4/(x+2))==0
