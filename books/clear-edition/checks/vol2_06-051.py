from _v2ch56 import *
ex,pr=load('06-051'); new=[ex.pop(i-1) for i in (13, 9, 8, 4)][::-1]; n,w,x,h,t=symbols('n w x h t'); S=lambda e:set(solve(e))
def run(e,b,want):
    assert S(e)==want
    for r in rows(b):
        if r and not re.search(r'\\text\{(?! or )',r): assert sols(r.replace(r'\tfrac',r'\frac'))==want,r
E=[(n*(n+1)-132,{-12,11}),(n*(n+2)-168,{-14,12}),(n**2-4*n-5,{5,-1}),(w*(w+4)-96,{-12,8}),((12+2*x)*(16+2*x)-396,{-17,3}),(h*(h+3)/2-20,{-8,5}),
 (-16*t**2+32*t+48,{3,-1}),(-16*t**2+64*t,{0,4}),(-5*t**2+20*t-15,{1,3})]
assert len(E)==len(ex)
for (q,b),(e,v) in zip(ex,E): run(e,b,v)
A=[(n*(n+1)-56,{7,-8}),(n*(n+2)-143,{11,-13}),(n**2-5*n-24,{8,-3}),(w*(w+5)-24,{3,-8}),(w*(w+3)-180,{12,-15}),(w*(2*w+2)-40,{4,-5}),
 (h*(h+4)/2-30,{6,-10}),((8+2*x)*(10+2*x)-120,{1,-10}),(-16*t**2+80*t,{0,5}),(-16*t**2+16*t+96,{3,-2}),(-5*t**2+25*t-30,{2,3}),((10-2*x)**2-36,{2,8})]
for e,v in A: assert S(e)==v,(e,S(e))
assert len(A)==len(pr) and 3*8==24 and 12*15==180 and 4*10==40; print(len(ex),len(pr))
# added examples: 4, 8, 9, 13
for (q,b),(e,v) in zip(new,[(n*(n+2)-195,{13,-15}),(w*(2*w+3)-65,{5,Rational(-13,2)}),(w*(w+6)-40,{4,-10}),(-16*t**2+144,{3,-3})]): run(e,b,v)
