from tex_v2c78 import *
simplify_topic('07-056',skip=lambda a:'student' in a)
# added examples
x=S.Symbol('x')
assert S.cancel(6/x**2/(9/x)-2/(3*x))==0 and S.cancel((x**2+4*x)/3/((x**2-16)/6)-2*x/(x-4))==0
assert S.cancel((1/(x+5)-S.Rational(1,5))/x+1/(5*(x+5)))==0 and S.cancel((1+1/x)/2-(x+1)/(2*x))==0
