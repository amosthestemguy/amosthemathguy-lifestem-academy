from _v2ch56 import *
ex,pr=load('06-999'); x,t=symbols('x t'); S=lambda e:set(solve(e))
A=L('x^2+12x+35'); assert eq(A,L('(x+5)(x+7)')) and A.subs(x,10)==15*17
for i,e,v in ((1,x**2+(x+7)**2-169,{5,-12}),(2,40*x-2*x**2-150,{5,15})):
    assert S(e)==v
    for r in rows(ex[i][1]):
        if not re.search(r'\\text\{(?! or )',r): assert sols(r)==v,r
f=[('6x^2+9x','3x(2x+3)'),('8x^2+14x+3','(2x+3)(4x+1)'),('9x^2+30x+25','(3x+5)^2'),('x^2-9','(x-3)(x+3)'),('2x^3+6x^2+5x+15','(x+3)(2x^2+5)')]
for a,b in f: assert eq(L(a),L(b))
assert 11**2-9==112
for e,v in ((x**2+(x+2)**2-100,{6,-8}),(x**2+(x+1)**2-85,{6,-7}),(x*(x+4)-96,{8,-12}),(-x**2+30*x-200,{10,20}),(-16*t**2+16*t+32,{2,-1})): assert S(e)==v
assert len(pr)==10; print(len(ex),len(pr))
