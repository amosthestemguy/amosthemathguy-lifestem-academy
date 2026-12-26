from tex_v2c78 import *
x,y=SY['x'],SY['y']; T=items('08-067')
def std(eq):                                # center, r^2 from any circle equation
    l,r=[sym(t) for t in eq.split('=')]; p=S.expand(l-r); A=p.coeff(x,2); assert A==p.coeff(y,2)!=0
    p=S.expand(p/A); h=-p.coeff(x,1).subs(y,0)/2; k=-p.coeff(y,1).subs(x,0)/2
    return h,k,h**2+k**2-p.subs({x:0,y:0})
pt=lambda t:[tuple(sym(u) for u in m) for m in re.findall(r'\(\s*(-?\d+),(-?\d+)\)',t)]
n=0
for k,a,b in T:
    eqs=[m for m in maths(a) if '=' in m and 'x^2' in m or ')^2' in m]
    if eqs and 'Is ' not in a and 'Complete' not in a:       # read / complete the square
        h,kk,r2=std(eqs[0]); fin=b if k=='pr' else rows(b)[-1]
        assert pt(fin)[-1]==(h,kk),a; rr=re.search(r'r=([^$&]*)',fin)[1]; assert S.simplify(sym(rr)-S.sqrt(r2))==0,a; n+=1
        if k=='ex':
            for q in rows(b):
                if q.count('=')==1 and 'x' in q and 'text' not in q and q.count('y')>0: assert std(q)==(h,kk,r2),q
    elif 'enter' in a or 'iameter' in a:                      # write the equation
        P0=pt(a)
        if 'iameter' in a: (p,q),(u,v)=P0; h,kk=S.Rational(p+u,2),S.Rational(q+v,2); r2=(u-h)**2+(v-kk)**2
        elif 'passes' in a: (h,kk),(u,v)=P0; r2=(u-h)**2+(v-kk)**2
        else: (h,kk),=P0; r2=sym(re.search(r'radius \$?([^$.]*)',a)[1])**2
        assert std((b.strip('$') if k=='pr' else rows(b)[-1]))==(h,kk,r2),(a,h,kk,r2); n+=1
assert n==len(T)-4, n                                        # other 4: point on circle (3), complete the square (1)
assert 3**2+4**2==25 and (-6)**2+8**2==100 and 5**2+9**2==106 and S.expand((x+3)**2)==x**2+6*x+9
# added examples
for c,k,r2,e in [(0,-6,50,x**2+(y+6)**2-50),(-2,7,16,(x+2)**2+(y-7)**2-16),(3,-2,7,(x-3)**2+(y+2)**2-7),(5,0,16,x**2+y**2-10*x+9)]: assert S.expand((x-c)**2+(y-k)**2-r2-e)==0
assert S.sqrt(50)==5*S.sqrt(2)
