from vol2_ch01_02_tools import *
ex,pr=items('01-005'); formula_topic(ex,pr,'01-005')
u=Symbol('u'); F=lambda e:solve(e,u)
assert F(2*15+2*u-54)==[12] and F(Rational(9,5)*u+32-95)==[35] and F(1500*u*2-180)==[Rational(6,100)]            # examples 14-16
assert F(Rational(1,2)*10*u-30)==[6] and F(60*u-150)==[Rational(5,2)] and F(Rational(9,5)*u+32-68)==[20] and F(Rational(1,2)*u*(5+11)-48)==[6]   # practice 13-16
# added examples: 5, 12, 13, 17
A,b,v,a,y=symbols('A b v a y')
assert F(b*u/2-A)==[2*A/b] and simplify(solve(v-(y+a*u),u)[0]-(v-y)/a)==0 and simplify(F(2*u+6-y)[0]-(y/2-3))==0 and F(10*6*u-240)==[4]
