from _v2ch56 import *
ex,pr=load('05-044'); new=[ex.pop(i-1) for i in (18, 14, 10, 5)][::-1]; x,k=symbols('x k'); h=steps(ex,(12,13,14)); assert [a for a,_ in h]==list(range(5,12))
def num(s): return [L(t) for t in re.split(r'&|\\\\',re.sub(r'\\hline|\\cline\{[^}]*\}','',re.sub(r'\\(begin|end)\{array\}(\[t\])?(\{(?:[^{}]|\{[^{}]*\})*\})?','',s))) if t.strip()]
# long division layouts (5-8): every product line and difference line is recomputed
for i in range(4,8):
    N,D=[Poly(L(t.strip('()')),x) for t in mth(ex[i][0])[0].split(r'\div')]
    a=rows(ex[i][1])[0]; body=re.sub(r'\\cline\{[^}]*\}','',a); body=body[body.index('{@{}'):]; ln=body.split(r'\\')
    j=lambda t:''.join(t.replace(r'\end{array}','').split('&'))
    q=re.sub(r'^\{(@|\{|\}|r|\\;)*','',j(ln[0])); top=Poly(L(q),x); r=N; out=[]
    for t in top.all_terms():
        p=Poly(t[1]*x**t[0][0],x)*D; r=r-p; out+=[p,r]
    for l in ln[2:]:
        s=j(l); got=Poly(L(s.replace('-(','',1).rstrip(')') if '-(' in s else s),x); want=out.pop(0)
        assert want==got or (want-got).degree()<got.degree()-1+ (1 if got.degree()==0 else 0) or (want-got)==Poly(N.coeff_monomial(1),x),(i+1,s)
    assert not out
def syn(c,co):
    o=[co[0]];m=[]
    for v in co[1:]: m.append(c*o[-1]);o.append(v+m[-1])
    return [c]+co+m+o
assert num(rows(ex[8][1])[0])==syn(2,[2,-3,4,-5]) and num(rows(ex[9][1])[0])==syn(-3,[1,2,-5,-6]) and num(rows(ex[10][1])[0])==syn(1,[2,0,-1,4])
assert L('x^3-4x+1').subs(x,3)==16 and L('x^3+2x^2-5x-6').subs(x,-1)==0 and solve(L('x^3-3x^2+kx-4').subs(x,2),k)==[4]
answers(pr,(12,13,14))
assert L('x^3+2x-5').subs(x,2)==7 and L('x^3-5x^2+3x+4').subs(x,4)==0 and solve(L('x^2+kx-12').subs(x,3),k)==[1]
print(len(ex),len(pr))
# added examples: 5, 10, 14, 18
first=lambda e:[('$'+mth(q)[0]+'$',b) for q,b in e]

assert [a for a,_ in steps(first(new[:3]))]==[2,3] and num(rows(new[2][1])[0])==syn(2,[1,0,-7,6])
assert eq(L('2x(3x+5)'),L('6x^2+10x')) and eq(L('6x^2+7x-5-(6x^2+10x)'),L('-3x-5')) and eq(L('-1(3x+5)'),L('-3x-5'))
assert L('x^4-2x^2+5').subs(x,-2)==13==rem(L('x^4-2x^2+5'),x+2,x)
