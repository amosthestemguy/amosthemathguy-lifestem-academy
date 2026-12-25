from vol2_ch01_02_tools import *
ex,pr=items('01-005'); formula_topic(ex,pr,'01-005')
u=Symbol('u'); F=lambda e:solve(e,u)
assert F(2*15+2*u-54)==[12] and F(Rational(9,5)*u+32-95)==[35] and F(1500*u*2-180)==[Rational(6,100)]            # examples 11-13
assert F(Rational(1,2)*10*u-30)==[6] and F(60*u-150)==[Rational(5,2)] and F(Rational(9,5)*u+32-68)==[20] and F(Rational(1,2)*u*(5+11)-48)==[6]   # practice 13-16
