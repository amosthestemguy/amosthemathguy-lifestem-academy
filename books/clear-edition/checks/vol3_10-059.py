from sympy import symbols,solve
x=symbols('x')
A=lambda a1:{k:(a1 if k in(1,4,5,8) else 180-a1) for k in range(1,9)}   # all eight from angle 1
def g(k,v,q): a=A(v if k in(1,4,5,8) else 180-v); return a[q]
assert [g(2,68,6),g(4,115,5),g(1,104,8),g(3,72,5)]==[68,115,104,108]
assert A(115)=={1:115,4:115,5:115,8:115,2:65,3:65,6:65,7:65} and A(124)[2]==56 and set(A(90).values())=={90}
assert [g(1,112,5),g(3,59,6),g(2,81,7),g(4,126,6),g(8,95,1),g(2,58,1)]==[112,59,81,54,95,122]
S=(1,4,5,8)
def f(i,e,j,h):
    s=solve(e-h if (i in S)==(j in S) else e+h-180,x)[0]; return s,e.subs(x,s),h.subs(x,s)
assert f(3,4*x+6,6,6*x-24)==(15,66,66) and f(4,3*x+11,6,2*x+19)==(30,101,79)
assert f(2,5*x-20,7,3*x+10)==(15,55,55) and f(1,7*x-1,5,5*x+27)==(14,97,97)
assert f(3,2*x+10,6,3*x-20)==(30,70,70) and f(1,9*x-4,5,7*x+22)==(13,113,113) and f(4,3*x+15,6,2*x+25)==(28,99,81)
assert f(1,6*x+12,8,8*x-22)==(17,114,114) and f(2,3*x,8,7*x)==(18,54,126)
# Proofs re-read by hand: Ex 10-12, Pr 14.
# added examples
assert 180-110==70 and 4*(62+118)==720 and 4*25==100 and 2*25+30==80
