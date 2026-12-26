from sympy import symbols,solve
x=symbols('x'); S=(1,4,5,8)
par=lambda i,a,j,b:(a==b if (i in S)==(j in S) else a+b==180) if (i<5)!=(j<5) else None
assert [par(3,72,5,108),par(1,124,8,126),par(2,67,6,67),par(2,80,3,80)]==[True,False,True,None]
assert [par(4,121,8,121),par(3,64,6,66),par(4,95,6,85),par(2,71,7,71),par(5,102,8,102),par(3,88,5,88)]==[True,False,True,True,None,False]
def f(i,e,j,h): s=solve(e-h if (i in S)==(j in S) else e+h-180,x)[0]; return s,e.subs(x,s)
assert f(2,5*x-7,6,3*x+19)==(13,58) and f(3,4*x+6,6,6*x-18)==(12,54) and f(3,2*x+30,5,4*x)==(25,80) and f(1,8*x+3,8,10*x-23)==(13,107)
assert [f(1,7*x-10,5,5*x+20)[0],f(4,6*x+5,5,8*x-29)[0],f(4,5*x+12,6,3*x+8)[0],f(2,9*x-13,7,4*x+27)[0]]==[15,17,20,8]
assert (3*25+20,5*25-40)==(95,85)
# By hand: proofs Ex 9-11, Pr 12; converse Pr 13; Pr 14.
# added examples
assert 105+75==180 and 7*15+3==9*15-27==108
