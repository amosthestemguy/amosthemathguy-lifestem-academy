# Proofs solved by hand line by line: Ex 4,5,6,8,9,10; Pr 6,8,9,10,11,12. Name-the-property: Ex 1-3, Pr 1-5.
# The algebra in each proof is confirmed here with letters.
from sympy import *
x,a,b,c=symbols('x a b c'); S=lambda e:solve(e,x)[0]
AB=CD=a; BC=b; assert (AB+BC)-(BC+CD)==0                                   # Ex 4 (points A,B,C,D)
assert solve((a+b)-(b+c),a)==[c]                                            # Ex 5, Ex 9 converse, Pr 11
v=S(2*x+3-(5*x-9)); assert v==4 and 2*v+3==11==5*v-9 and 2*11==22           # Ex 7
assert 72/2==36 and 21-8==13 and 180/2==90
v=S(5*x-3-(2*x+9)); assert v==4 and 5*v-3==17==2*v+9 and 2*17==34           # Pr 7
# added examples
assert 3*10+5==5*10-15==35 and 6+6==12
